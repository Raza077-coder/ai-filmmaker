# test_video.py
import cv2
import numpy as np
import os

print("🎬 Testing video creation...")

# Create output directory
os.makedirs("outputs", exist_ok=True)

# Video settings
fps = 24
duration = 3  # seconds
width, height = 640, 480

# Create video writer
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('outputs/test_video.mp4', fourcc, fps, (width, height))

# Create frames
for i in range(fps * duration):
    # Create colorful frame
    frame = np.zeros((height, width, 3), dtype=np.uint8)
    frame[:] = [i % 255, 100, 150]
    
    # Add text
    cv2.putText(frame, f"Frame {i+1}", (200, 240), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    out.write(frame)

out.release()

# Check if video created
if os.path.exists('outputs/test_video.mp4'):
    size = os.path.getsize('outputs/test_video.mp4')
    print(f"✅ Video created! Size: {size} bytes")
    print(f"📁 Location: outputs/test_video.mp4")
else:
    print("❌ Video creation failed")

# Try to read video
cap = cv2.VideoCapture('outputs/test_video.mp4')
if cap.isOpened():
    print("✅ Video can be read")
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"   Frames: {frame_count}")
    cap.release()
else:
    print("❌ Cannot read video")