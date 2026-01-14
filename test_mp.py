try:
    import mediapipe as mp
    print("MediaPipe imported successfully")
    print(f"Solutions: {dir(mp.solutions)}")
    from mediapipe.python.solutions import face_mesh
    print("FaceMesh imported manually")
except Exception as e:
    print(f"Error: {e}")
