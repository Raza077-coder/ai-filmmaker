import cv2
import numpy as np
from PIL import Image
import os
from moviepy.editor import ImageSequenceClip, AudioFileClip, CompositeVideoClip

class VideoGenerator:
    def __init__(self):
        pass
    
    def create_camera_movement(self, image_path, movement_type="zoom_in", duration=5):
        """
        Static image mein camera movement add karta hai
        """
        # Load image
        img = cv2.imread(image_path)
        height, width = img.shape[:2]
        
        # Video settings
        fps = 24
        total_frames = duration * fps
        
        frames = []
        
        for i in range(total_frames):
            if movement_type == "zoom_in":
                # Zoom in effect
                scale = 1.0 + (i / total_frames) * 0.3
                new_width = int(width / scale)
                new_height = int(height / scale)
                
                # Crop center
                x = (width - new_width) // 2
                y = (height - new_height) // 2
                cropped = img[y:y+new_height, x:x+new_width]
                frame = cv2.resize(cropped, (width, height))
                
            elif movement_type == "pan_right":
                # Pan right effect
                shift = int((i / total_frames) * width * 0.2)
                frame = np.roll(img, shift, axis=1)
                
            elif movement_type == "pan_up":
                # Pan up effect
                shift = int((i / total_frames) * height * 0.2)
                frame = np.roll(img, -shift, axis=0)
            
            else:  # static
                frame = img.copy()
            
            frames.append(frame)
        
        return frames
    
    def create_transition(self, img1_path, img2_path, transition_type="fade", duration=2):
        """
        Do images ke beech transition
        """
        img1 = cv2.imread(img1_path)
        img2 = cv2.imread(img2_path)
        
        # Resize img2 to match img1
        img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))
        
        fps = 24
        total_frames = duration * fps
        
        frames = []
        
        for i in range(total_frames):
            alpha = i / total_frames
            
            if transition_type == "fade":
                frame = cv2.addWeighted(img1, 1-alpha, img2, alpha, 0)
            
            elif transition_type == "slide_left":
                shift = int(alpha * img1.shape[1])
                frame = np.zeros_like(img1)
                frame[:, :-shift] = img1[:, shift:]
                frame[:, -shift:] = img2[:, -shift:]
            
            else:  # wipe
                frame = img2.copy()
            
            frames.append(frame)
        
        return frames
    
    def create_video_from_scenes(self, scene_images, output_path, fps=24):
        """
        All scenes ko jod kar video banata hai
        """
        all_frames = []
        
        for i, scene_path in enumerate(scene_images):
            # Add camera movement to each scene
            if i % 2 == 0:
                movement = "zoom_in"
            else:
                movement = "pan_right"
            
            frames = self.create_camera_movement(scene_path, movement, duration=3)
            all_frames.extend(frames)
            
            # Add transition between scenes
            if i < len(scene_images) - 1:
                transition_frames = self.create_transition(
                    scene_path, 
                    scene_images[i+1],
                    "fade",
                    duration=1
                )
                all_frames.extend(transition_frames)
        
        # Save video
        height, width = cv2.imread(scene_images[0]).shape[:2]
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
        
        for frame in all_frames:
            out.write(frame)
        
        out.release()
        
        return output_path