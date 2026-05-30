How It Works
Model Loading: The script initializes yolov8n.pt. If the file is not present locally, the Ultralytics API will safely download it to your project folder.

Hardware Connection: A connection to the default system webcam (Index 0) is opened using DirectShow to guarantee stable memory block operations during frame reading.

Inference Loop: - Captures frame-by-frame matrices from the camera.

Feeds the frame into the neural network with a confidence threshold filter (conf=0.5). Only predictions with greater than 50% statistical certainty are accepted.

Annotates the frame by overlaying bounding boxes, class names, and confidence scores.

Display: Renders the annotated matrix stream to a GUI window interface.

Usage Instructions
Execute the script from your IDE (e.g., PyCharm) or directly via your terminal:

Bash
python main.py
A window titled "Object Detection (Press 'q' to exit)" will appear showing your live webcam feed.

Position target objects (such as your phone or a bottle) in front of the camera to see live tracking.

To exit: Ensure the webcam display window is selected and press the q key on your keyboard.

Troubleshooting Window Errors
1. "Failed to capture image" or "Could not open webcam"
Device Conflict: Ensure no other software (Zoom, MS Teams, Discord, or the Windows Camera App) is currently utilizing your camera hardware.

Index Matrix: If you use an external USB webcam or have virtual cameras (like OBS Virtual Camera) installed, index 0 may point to a dead stream. Change the initialization line in the code to try a different index:

Python
cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)  # Try changing 0 to 1 or 2
2. Low Performance / Lag
The nano model (yolov8n.pt) is optimized for CPU execution. However, if your computer houses an NVIDIA GPU, verify that CUDA toolkit configurations are active to accelerate processing speeds significantly.
"""

Write the content to a file
file_path = "readme.txt"
with open(file_path, "w", encoding="utf-8") as file:
file.write(readme_content.strip())

print(f"File created successfully: {file_path}")
