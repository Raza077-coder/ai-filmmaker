from gtts import gTTS
import os
import pygame
import numpy as np
from moviepy.editor import AudioFileClip, CompositeAudioClip

class AudioGenerator:
    def __init__(self):
        pygame.mixer.init()
    
    def generate_voiceover(self, text, language='hi', output_path='temp/voiceover.mp3'):
        """
        Text to speech conversion
        """
        tts = gTTS(text=text, lang=language, slow=False)
        tts.save(output_path)
        return output_path
    
    def generate_background_music(self, genre, duration):
        """
        Background music generate karta hai
        Note: Actual music generation ke liye external API chahiye
        """
        # Simple beep pattern for demo
        import simpleaudio as sa
        
        frequency = 440  # A4 note
        sample_rate = 44100
        t = np.linspace(0, duration, int(sample_rate * duration))
        
        if genre == "Dramatic":
            wave = np.sin(frequency * 2 * np.pi * t) * np.exp(-t/2)
        elif genre == "Action":
            wave = np.sin(frequency * 4 * np.pi * t) * np.sin(10 * np.pi * t)
        elif genre == "Sad":
            wave = np.sin(frequency * 1.5 * np.pi * t) * np.exp(-t/3)
        else:
            wave = np.sin(frequency * 2 * np.pi * t)
        
        # Convert to 16-bit PCM
        audio = wave * (2**15 - 1) / np.max(np.abs(wave))
        audio = audio.astype(np.int16)
        
        # Save as WAV
        import scipy.io.wavfile as wav
        wav.write('temp/music.wav', sample_rate, audio)
        
        return 'temp/music.wav'
    
    def merge_audio(self, voiceover_path, music_path, output_path):
        """
        Voice aur music ko mix karta hai
        """
        voice = AudioFileClip(voiceover_path)
        music = AudioFileClip(music_path)
        
        # Adjust volumes
        voice = voice.volumex(1.0)  # Full volume
        music = music.volumex(0.3)   # Background volume
        
        # Mix
        final_audio = CompositeAudioClip([voice, music])
        
        # Save
        final_audio.write_audiofile(output_path)
        
        return output_path