print("Testing basic Python functionality...")

# Test without OpenCV first
def simple_emotion_test():
    print("Simple Emotion Detection Test")
    print("1. Happy - Type 'happy'")
    print("2. Sad - Type 'sad'") 
    print("3. Neutral - Type 'neutral'")
    
    while True:
        emotion = input("Enter your emotion (or 'quit'): ").lower()
        
        if emotion == 'quit':
            break
        elif emotion in ['happy', 'sad', 'neutral', 'surprised']:
            print(f"AI detected: {emotion.upper()}")
            if emotion == 'sad':
                print("✓ Sadness detection working!")
        else:
            print("Unknown emotion. Try: happy, sad, neutral")

if __name__ == "__main__":
    simple_emotion_test()