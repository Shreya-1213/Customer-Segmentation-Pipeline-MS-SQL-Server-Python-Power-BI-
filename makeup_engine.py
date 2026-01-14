import cv2
import mediapipe as mp
import numpy as np

class MakeupEngine:
    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=True,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5
        )
        
        # --- INDICES ---
        self.LIPS_INDICES = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185]
        
        # Eye Contours (The hole/opening) - used for exclusion
        self.LEFT_EYE_CONTOUR = [362, 382, 381, 380, 374, 373, 390, 249, 263, 466, 388, 387, 386, 385, 384, 398]
        self.RIGHT_EYE_CONTOUR = [33, 7, 163, 144, 145, 153, 154, 155, 133, 173, 157, 158, 159, 160, 161, 246]
        
        # Eye Top Arcs (For defining the bottom of the eyeshadow region)
        self.LEFT_EYE_TOP = [263, 249, 390, 373, 374, 380, 381, 382, 362]
        self.RIGHT_EYE_TOP = [33, 246, 161, 160, 159, 158, 157, 173, 133]
        
        # Eyebrows (For defining the top of the eyeshadow region)
        self.LEFT_EYEBROW = [336, 296, 334, 293, 300, 276, 283, 282, 295, 285]
        self.RIGHT_EYEBROW = [70, 63, 105, 66, 107, 46, 53, 52, 65, 55]

        # Cheeks
        self.LEFT_CHEEK_INDICES = [116, 117, 118, 123, 147, 187, 205] 
        self.RIGHT_CHEEK_INDICES = [345, 346, 347, 352, 376, 411, 425]
        
        # Eyeliner (Upper Lash Line)
        self.LEFT_LINER_INDICES = [362, 382, 381, 380, 374, 373, 390, 249, 263]
        self.RIGHT_LINER_INDICES = [33, 7, 163, 144, 145, 153, 154, 155, 133]
        
        # Face Oval (For Base)
        self.FACE_OVAL = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136, 172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109]

    def detect_landmarks(self, image):
        """Detects landmarks in the image."""
        results = self.face_mesh.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
        if not results.multi_face_landmarks:
            return None
        return results.multi_face_landmarks[0]

    def _get_points(self, landmarks, indices, w, h):
        points = []
        for idx in indices:
            pt = landmarks.landmark[idx]
            x, y = int(pt.x * w), int(pt.y * h)
            points.append([x, y])
        return np.array(points, dtype=np.int32)
        
    def apply_base(self, image, landmarks, intensity=0.5):
        """Applies skin smoothing (foundation) to the face area."""
        h, w, _ = image.shape
        
        # Create face mask
        mask = np.zeros((h, w), dtype=np.uint8)
        points = self._get_points(landmarks, self.FACE_OVAL, w, h)
        cv2.fillPoly(mask, [points], 255)
        
        # Smooth the whole image heavily
        smoothed = cv2.bilateralFilter(image, 9, 75, 75)
        
        # Soften the mask edge
        mask = cv2.GaussianBlur(mask, (51, 51), 0)
        mask_norm = mask.astype(float) / 255.0
        mask_norm = np.stack([mask_norm]*3, axis=2)
        
        # Blend based on intensity
        # base_alpha determines how much smoothed skin we show
        base_alpha = intensity * mask_norm
        
        out = image.astype(float) * (1 - base_alpha) + smoothed.astype(float) * base_alpha
        return out.astype(np.uint8)

    def apply_liner(self, image, landmarks, indices, color, opacity=0.8):
        """Applies eyeliner."""
        h, w, _ = image.shape
        points = self._get_points(landmarks, indices, w, h)
        
        # Use simple polyline drawing
        overlay = image.copy()
        
        # Thickness depends on image size
        thickness = max(2, int(h / 300))
        
        cv2.polylines(overlay, [points], False, color, thickness, cv2.LINE_AA)
        
        return cv2.addWeighted(overlay, opacity, image, 1 - opacity, 0)

    def apply_color(self, image, landmarks, indices, color, opacity=0.4, blur_kernel=(15, 15), 
                    exclude_indices=None, use_convex_hull=False):
        """Applies color using a 'Multiply' blend mode to preserve texture, with optional exclusion."""
        h, w, _ = image.shape
        mask = np.zeros((h, w), dtype=np.uint8)
        
        points = self._get_points(landmarks, indices, w, h)
        
        if len(points) == 0:
            return image

        if use_convex_hull:
            points = cv2.convexHull(points)
            cv2.fillPoly(mask, [points], 255)
        else:
            cv2.fillPoly(mask, [points], 255)
            
        # Handle exclusion (e.g., subtract eye opening from eyeshadow)
        if exclude_indices:
            exclude_mask = np.zeros((h, w), dtype=np.uint8)
            exclude_points = self._get_points(landmarks, exclude_indices, w, h)
            if len(exclude_points) > 0:
                cv2.fillPoly(exclude_mask, [exclude_points], 255)
                # Subtract: mask AND (NOT exclude_mask)
                mask = cv2.bitwise_and(mask, cv2.bitwise_not(exclude_mask))
            
        # Blur the mask significantly for soft makeup look
        mask_blurred = cv2.GaussianBlur(mask, blur_kernel, 0)
        
        # Normalize mask to 0-1
        mask_norm = mask_blurred.astype(float) / 255.0
        
        # Prepare color layer (Multiply/Tint effect)
        # We want to tint the image towards the target color, preserving luminance/texture.
        color_norm = np.array(color, dtype=float) / 255.0
        img_float = image.astype(float)
        
        # Tinted version of the image: Multiply original image by normalized color
        # Ideally, we want to shift the Hue/Sat. 
        # Simple Multiply: Result = Image * ColorNorm. 
        # E.g. (200, 200, 200) * (0, 0, 1)[Red] = (0, 0, 200) -> Dark Red.
        # This looks good for lipstick and eyeshadow on skin.
        tinted = img_float * color_norm
        
        # Blend: Output = Image * (1 - Alpha) + Tinted * Alpha
        effective_alpha = mask_norm * opacity
        effective_alpha = np.stack([effective_alpha]*3, axis=2)
        
        out = img_float * (1 - effective_alpha) + tinted * effective_alpha
        
        return np.clip(out, 0, 255).astype(np.uint8)

    def apply_makeup(self, image, look_config):
        """Applies makeup based on the configuration."""
        landmarks = self.detect_landmarks(image)
        if not landmarks:
            return image # Return original if no face found
        
        output_image = image.copy()
        
        # 1. Base (Foundation)
        if 'base' in look_config and look_config['base'] and look_config['base'] > 0:
             output_image = self.apply_base(output_image, landmarks, intensity=look_config['base'])
        
        # 2. Lipstick
        if look_config.get('lip_color'):
            output_image = self.apply_color(
                output_image, 
                landmarks, 
                self.LIPS_INDICES, 
                look_config['lip_color'], 
                opacity=look_config.get('lip_opacity', 0.4),
                blur_kernel=(7, 7) # Slightly softer
            )
 
        # 3. Eyeshadow
        if look_config.get('eye_color'):
            # Left Eye Shadow
            output_image = self.apply_color(
                output_image, 
                landmarks, 
                self.LEFT_EYEBROW + self.LEFT_EYE_TOP, 
                look_config['eye_color'], 
                opacity=look_config.get('eye_opacity', 0.2),
                blur_kernel=(45, 45), 
                exclude_indices=self.LEFT_EYE_CONTOUR,
                use_convex_hull=True
            )
            # Right Eye Shadow
            output_image = self.apply_color(
                output_image, 
                landmarks, 
                self.RIGHT_EYEBROW + self.RIGHT_EYE_TOP,
                look_config['eye_color'], 
                opacity=look_config.get('eye_opacity', 0.2),
                blur_kernel=(45, 45),
                exclude_indices=self.RIGHT_EYE_CONTOUR,
                use_convex_hull=True
            )
            
        # 4. Eyeliner
        if look_config.get('liner_color'):
             output_image = self.apply_liner(
                output_image,
                landmarks,
                self.LEFT_LINER_INDICES,
                look_config['liner_color'],
                opacity=look_config.get('liner_opacity', 0.6)
             )
             output_image = self.apply_liner(
                output_image,
                landmarks,
                self.RIGHT_LINER_INDICES,
                look_config['liner_color'],
                opacity=look_config.get('liner_opacity', 0.6)
             )
 
        # 5. Blush
        if look_config.get('blush_color'):
            output_image = self.apply_color(
                output_image,
                landmarks,
                self.LEFT_CHEEK_INDICES,
                look_config['blush_color'],
                opacity=look_config.get('blush_opacity', 0.2),
                blur_kernel=(85, 85), 
                use_convex_hull=True
            )
            output_image = self.apply_color(
                output_image,
                landmarks,
                self.RIGHT_CHEEK_INDICES,
                look_config['blush_color'],
                opacity=look_config.get('blush_opacity', 0.2),
                blur_kernel=(85, 85),
                use_convex_hull=True
            )
            
        return output_image
