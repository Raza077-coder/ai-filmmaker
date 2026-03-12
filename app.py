import streamlit as st
import cv2
import numpy as np
import os
from datetime import datetime
import time
import base64

# Page config
st.set_page_config(
    page_title="🎬 ALI AI - Film Maker",
    page_icon="🎥",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 30px;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 30px;
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 18px;
        padding: 10px 25px;
        border-radius: 25px;
        border: none;
        font-weight: bold;
        width: 100%;
    }
    .video-container {
        background: black;
        padding: 10px;
        border-radius: 15px;
        margin: 20px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("""
    <div class="main-header">
        <h1>🎬 AI Chitrakaar - <span style='color: #ffd700;'>ALI AI</span> ka Cinematic Studio</h1>
        <p style='font-size: 20px;'>✨ Apni Kahani, Apni Film - Ab Video banegi! ✨</p>
    </div>
""", unsafe_allow_html=True)

# Video Generator Class
class VideoGenerator:
    def __init__(self):
        self.fps = 24
    
    def create_video(self, scenes, output_path):
        try:
            width, height = 854, 480
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(output_path, fourcc, self.fps, (width, height))
            
            colors = [(255,100,100), (100,255,100), (100,100,255), (255,255,100)]
            
            for idx, scene in enumerate(scenes):
                color = colors[idx % len(colors)]
                
                for frame in range(3 * self.fps):
                    # Create frame
                    img = np.zeros((height, width, 3), dtype=np.uint8)
                    
                    # Gradient
                    for y in range(height):
                        alpha = y / height
                        img[y, :] = [
                            int(color[0] * (1-alpha)),
                            int(color[1] * (1-alpha)),
                            int(color[2] * (1-alpha))
                        ]
                    
                    # Text
                    cv2.putText(img, f"SCENE {idx+1}", (50, 80), 
                               cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255,255,255), 3)
                    
                    # Scene text
                    y_pos = 200
                    words = scene.split()
                    line = ""
                    for word in words:
                        if len(line + " " + word) < 40:
                            line += " " + word if line else word
                        else:
                            cv2.putText(img, line, (50, y_pos), 
                                       cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255,255,255), 2)
                            y_pos += 40
                            line = word
                    if line:
                        cv2.putText(img, line, (50, y_pos), 
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255,255,255), 2)
                    
                    cv2.putText(img, "ALI AI", (700, 440), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,215,0), 2)
                    
                    out.write(img)
            
            out.release()
            
            if os.path.exists(output_path) and os.path.getsize(output_path) > 0:
                return output_path
            return None
        except Exception as e:
            st.error(f"Error: {e}")
            return None

# Main app
st.markdown("## 📝 Apni Kahani Likhein")

# Session state for story
if 'story_text' not in st.session_state:
    st.session_state.story_text = ""

story = st.text_area(
    "Koi bhi kahani likhein...",
    height=150,
    value=st.session_state.story_text,
    placeholder="Ek chota bachcha jungle mein kho jata hai...",
    key="story_input"
)

col1, col2 = st.columns(2)
with col1:
    num_scenes = st.slider("Scenes", 2, 5, 3)
with col2:
    duration = st.slider("Duration per scene", 2, 5, 3)

if st.button("🎥 FILM BANAYEIN", type="primary", use_container_width=True):
    if story:
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        try:
            # Create output dir
            os.makedirs("outputs", exist_ok=True)
            
            # Process story
            status_text.markdown("🔄 Story process ho rahi hai...")
            progress_bar.progress(30)
            
            sentences = [s.strip() + "." for s in story.split('.') if len(s.strip()) > 5]
            if len(sentences) < num_scenes:
                sentences = sentences * (num_scenes // len(sentences) + 1)
            scenes = sentences[:num_scenes]
            
            # Generate video
            status_text.markdown("🎬 Video bana rahe hain...")
            progress_bar.progress(60)
            
            generator = VideoGenerator()
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            video_path = f"outputs/ALI_AI_Film_{timestamp}.mp4"
            
            result = generator.create_video(scenes, video_path)
            
            if result and os.path.exists(video_path):
                status_text.markdown("✅ Video taiyaar!")
                progress_bar.progress(100)
                time.sleep(0.5)
                
                # Clear progress
                progress_bar.empty()
                status_text.empty()
                
                st.balloons()
                st.success("🎉 Mubarak! Aapki film taiyaar hai!")
                
                # Read video file
                with open(video_path, 'rb') as f:
                    video_bytes = f.read()
                
                # Display video with proper controls
                st.markdown("### 🎥 Aapki Film:")
                
                # Method 1: st.video
                st.video(video_bytes)
                
                # Method 2: HTML5 with controls
                video_base64 = base64.b64encode(video_bytes).decode()
                st.markdown(f"""
                <div style='text-align: center; margin: 20px 0;'>
                    <video width="100%" controls>
                        <source src="data:video/mp4;base64,{video_base64}" type="video/mp4">
                        Your browser does not support video.
                    </video>
                </div>
                """, unsafe_allow_html=True)
                
                # Download button
                st.download_button(
                    label="📥 Download Film",
                    data=video_bytes,
                    file_name=f"ALI_AI_Film_{timestamp}.mp4",
                    mime="video/mp4",
                    use_container_width=True
                )
                
                # File info
                size_mb = os.path.getsize(video_path) / (1024 * 1024)
                st.info(f"📊 File size: {size_mb:.2f} MB | {len(scenes)} scenes | Duration: {len(scenes)*3} seconds")
                
            else:
                st.error("❌ Video generate nahi hui")
                
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    else:
        st.warning("⚠️ Pehle kuch likhiye!")

# Example stories
st.markdown("---")
st.markdown("### 📌 Try These Stories:")

examples = [
    ("🏠 Jungle Story", "Ek chota bachcha jungle mein kho jata hai. Ek sher uski madad karta hai. Dono dost ban jate hain."),
    ("🤖 Robot Story", "Ek robot insaan ki tarah feel karna seekh leta hai. Wo sabse dosti karta hai. Sab usse pyar karte hain."),
    ("🚀 Space Story", "Ek bachcha rocket bana leta hai. Wo chand par chala jata hai. Wahan aliens se milta hai.")
]

cols = st.columns(3)
for i, (name, text) in enumerate(examples):
    with cols[i]:
        if st.button(name, use_container_width=True):
            st.session_state.story_text = text
            st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; color: white;'>
    <p style='font-size: 18px; margin: 0;'>Made with 💖 by <span style='color: #ffd700; font-weight: bold;'>ALI RAZA</span> | © 2026</p>
    <p style='font-size: 14px; margin: 5px 0 0 0;'>✨ Ab har koi bana sakta hai film ✨</p>
</div>
""", unsafe_allow_html=True)