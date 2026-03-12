# debug_import.py

import sys
print("Python path:", sys.path)

print("\nChecking modules folder...")
import os
print("modules folder exists:", os.path.exists("modules"))
print("modules/video_generator.py exists:", os.path.exists("modules/video_generator.py"))

print("\nTrying to import...")
try:
    # Method 1: Direct import
    from modules.video_generator import VideoGenerator
    print("✅ Method 1: Direct import successful!")
    print(f"   Class: {VideoGenerator}")
    
except ImportError as e1:
    print(f"❌ Method 1 failed: {e1}")
    
    try:
        # Method 2: Import module then get class
        import modules.video_generator as vg
        print("✅ Method 2: Module imported successfully!")
        print(f"   Module contents: {dir(vg)}")
        
        if hasattr(vg, 'VideoGenerator'):
            print("✅ VideoGenerator class found!")
            VideoGenerator = vg.VideoGenerator
        else:
            print("❌ VideoGenerator class not found in module")
            
    except ImportError as e2:
        print(f"❌ Method 2 failed: {e2}")
        
        try:
            # Method 3: Check if file can be read
            with open("modules/video_generator.py", "r", encoding="utf-8") as f:
                content = f.read()
                if "class VideoGenerator" in content:
                    print("✅ 'class VideoGenerator' found in file!")
                else:
                    print("❌ 'class VideoGenerator' NOT found in file!")
                    print("First 500 chars of file:")
                    print(content[:500])
        except Exception as e3:
            print(f"❌ Method 3 failed: {e3}")

print("\nDone!")