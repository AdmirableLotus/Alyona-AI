import subprocess
import sys

def install_opencv():
    """Install OpenCV using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "opencv-python==4.8.1.78"])
        return True
    except subprocess.CalledProcessError:
        return False

def run_emotion_detection():
    """Run the emotion detection app"""
    try:
        import cv2
        print("OpenCV installed successfully!")
        
        # Run the enhanced emotion detection
        subprocess.run([sys.executable, "enhanced_emotion_detection.py"])
        
    except ImportError:
        print("Installing OpenCV...")
        if install_opencv():
            print("Installation complete! Run this script again.")
        else:
            print("Installation failed. Try manually: pip install opencv-python")

if __name__ == "__main__":
    run_emotion_detection()