from fastapi import FastAPI, File, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uvicorn
import numpy as np
import cv2
import base64
import os
from makeup_engine import MakeupEngine
from makeup_catalog import MakeupCatalog

app = FastAPI()

# Allow CORS for development simplicity
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

engine = MakeupEngine()

# Mount static files
app.mount("/static", StaticFiles(directory="."), name="static")

# Ensure storage directory exists
STORAGE_DIR = "stored_makeup"
if not os.path.exists(STORAGE_DIR):
    os.makedirs(STORAGE_DIR)

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open("index.html", "r") as f:
        return f.read()

def encode_image_to_base64(image):
    _, buffer = cv2.imencode('.jpg', image)
    return base64.b64encode(buffer).decode('utf-8')

@app.post("/analyze")
async def analyze_and_style(
    image: UploadFile = File(...),
    occasion: str = Form(...),
    style: str = Form(...)
):
    # Read image
    contents = await image.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    if img is None:
        return {"error": "Invalid image file"}

    # Resize if too large to speed up processing
    height, width = img.shape[:2]
    max_height = 800
    if height > max_height:
        scale = max_height / height
        img = cv2.resize(img, (int(width * scale), int(height * scale)))

    # Get Look Config from Catalog
    look_config = MakeupCatalog.get_look(occasion, style)
    
    # Generate Makeup
    styled_img = engine.apply_makeup(img, look_config)
    
    # Store Result Logic
    # We use a simple naming convention: occasion_style.png
    # But strictly speaking, user uploaded a NEW image, so we should probably hash it or just overwrite for this demo flow?
    # User asked: "Store results in an internal database structure like: { combination_id: ..., output_image_path: ... }"
    # We will save it with a timestamp or just overwrite "latest" for that combo to avoid disk fill? 
    # Let's use a unique name: timestamp_occasion_style.png
    import time
    timestamp = int(time.time())
    filename = f"{occasion.lower()}_{style.lower()}_{timestamp}.png"
    filepath = os.path.join(STORAGE_DIR, filename)
    
    cv2.imwrite(filepath, styled_img)
    
    b64_img = encode_image_to_base64(styled_img)
    
    # Construct Response
    result_data = {
        "combination_id": f"{occasion.lower()}_{style.lower()}",
        "occasion": occasion,
        "style": style,
        "makeup_metadata": {
            "name": look_config['name'],
            "description": look_config['description'],
            "base_intensity": look_config.get('base', 0),
            "lip_color": str(look_config.get('lip_color', 'None')),
            "eye_color": str(look_config.get('eye_color', 'None')),
             "blush_color": str(look_config.get('blush_color', 'None'))
        },
        "output_image_path": filepath,
        "image": b64_img # returned for display
    }
        
    return {"results": [result_data]} # List format to keep frontend compatible if desired, or update frontend

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)
