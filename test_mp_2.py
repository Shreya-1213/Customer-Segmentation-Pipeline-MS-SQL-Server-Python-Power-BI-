import sys
try:
    import mediapipe
    print(f"MediaPipe path: {mediapipe.__file__}")
    
    try:
        from mediapipe.python.solutions import face_mesh
        print("SUCCESS: imported mediapipe.python.solutions.face_mesh")
    except ImportError as e:
        print(f"FAILED to import face_mesh: {e}")

    try:
        import mediapipe.python.solutions as solutions
        print("SUCCESS: imported mediapipe.python.solutions")
        print(dir(solutions))
    except ImportError as e:
        print(f"FAILED to import solutions: {e}")

except Exception as e:
    print(f"General Error: {e}")
