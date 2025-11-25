import sys
import os

# Simple test without OpenCV dependencies
def test_emotion_detection():
    print("Testing Emotion Detection Application")
    print("=" * 40)
    
    # Check if we can import cv2
    try:
        import cv2
        print("✓ OpenCV is installed")
        
        # Test webcam access
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✓ Webcam is accessible")
            cap.release()
        else:
            print("✗ Webcam not accessible")
            return False
            
        # Test cascade files
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        if not face_cascade.empty():
            print("✓ Face detection cascade loaded")
        else:
            print("✗ Face detection cascade failed")
            return False
            
        print("\n🚀 Ready to run emotion detection!")
        print("\nRun: python enhanced_emotion_detection.py")
        return True
        
    except ImportError:
        print("✗ OpenCV not installed")
        print("\nInstall with: pip install opencv-python")
        return False

if __name__ == "__main__":
    test_emotion_detection()