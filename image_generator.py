import torch
from diffusers import StableDiffusionXLPipeline, EulerAncestralDiscreteScheduler
from PIL import Image
import os

class ImageGenerator:
    def __init__(self):
        # Load Stable Diffusion XL model
        self.model_id = "stabilityai/stable-diffusion-xl-base-1.0"
        
        # GPU ho to use karo, warna CPU
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        
        # Load pipeline
        self.pipeline = StableDiffusionXLPipeline.from_pretrained(
            self.model_id,
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32
        )
        
        # Better scheduler
        self.pipeline.scheduler = EulerAncestralDiscreteScheduler.from_config(
            self.pipeline.scheduler.config
        )
        
        self.pipeline.to(self.device)
    
    def generate_character(self, prompt, save_path):
        """
        Character image generate karta hai
        """
        character_prompt = f"""
        {prompt}, detailed character design, full body shot, 
        cinematic lighting, 8k resolution, highly detailed face,
        movie character concept art
        """
        
        with torch.no_grad():
            image = self.pipeline(
                character_prompt,
                num_inference_steps=50,
                guidance_scale=7.5,
                height=1024,
                width=1024
            ).images[0]
        
        image.save(save_path)
        return save_path
    
    def generate_background(self, prompt, save_path):
        """
        Background scene generate karta hai
        """
        background_prompt = f"""
        {prompt}, detailed environment, landscape, 
        movie background, 8k resolution, professional photography,
        wide angle lens
        """
        
        with torch.no_grad():
            image = self.pipeline(
                background_prompt,
                num_inference_steps=50,
                guidance_scale=7.5,
                height=1024,
                width=1792  # Wider for cinematic look
            ).images[0]
        
        image.save(save_path)
        return save_path
    
    def generate_scene(self, prompt, save_path):
        """
        Complete scene with characters and background
        """
        scene_prompt = f"""
        {prompt}, movie scene, cinematic composition,
        professional lighting, 8k resolution, photorealistic,
        film still from a major motion picture
        """
        
        with torch.no_grad():
            image = self.pipeline(
                scene_prompt,
                num_inference_steps=50,
                guidance_scale=7.5,
                height=1024,
                width=1792
            ).images[0]
        
        image.save(save_path)
        return save_path