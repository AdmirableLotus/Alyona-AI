import cv2

class EnhancedEmotionDetector:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
        self.smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
    
    def analyze_face_features(self, roi_gray):
        eyes = self.eye_cascade.detectMultiScale(roi_gray, 1.1, 5)
        smiles = self.smile_cascade.detectMultiScale(roi_gray, 1.8, 20)
        
        # Calculate face proportions for sadness detection
        h, w = roi_gray.shape
        upper_half = roi_gray[:h//2, :]
        lower_half = roi_gray[h//2:, :]
        
        # Simple brightness analysis (sad faces tend to have drooping features)
        upper_brightness = cv2.mean(upper_half)[0]
        lower_brightness = cv2.mean(lower_half)[0]
        
        return {
            'eyes': len(eyes),
            'smiles': len(smiles),
            'brightness_ratio': upper_brightness / (lower_brightness + 1),
            'eye_positions': eyes
        }
    
    def detect_emotion(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
        
        for (x, y, w, h) in faces:
            roi_gray = gray[y:y+h, x:x+w]
            features = self.analyze_face_features(roi_gray)
            
            # Enhanced emotion detection logic
            emotion = "Neutral"
            confidence = 0.5
            
            if features['smiles'] > 0:
                emotion = "Happy"
                confidence = 0.8
            elif features['eyes'] < 2:
                emotion = "Surprised"
                confidence = 0.6
            elif features['brightness_ratio'] > 1.1 and features['eyes'] >= 2:
                # Detect potential sadness based on facial structure
                emotion = "Sad"
                confidence = 0.7
            
            # Color coding for emotions
            colors = {
                'Happy': (0, 255, 0),
                'Sad': (255, 0, 0),
                'Surprised': (0, 255, 255),
                'Neutral': (255, 255, 255)
            }
            
            color = colors.get(emotion, (255, 255, 255))
            
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            cv2.putText(frame, f"{emotion} ({confidence:.1f})", (x, y-10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        
        return frame

def main():
    detector = EnhancedEmotionDetector()
    cap = cv2.VideoCapture(0)
    
    print("Enhanced Emotion Detection")
    print("To test sadness detection:")
    print("1. Look down slightly")
    print("2. Relax your facial muscles")
    print("3. Avoid smiling")
    print("Press 'q' to quit")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame = detector.detect_emotion(frame)
        
        # Add instructions on screen
        cv2.putText(frame, "Try looking sad to test detection", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        cv2.imshow('Enhanced Emotion Detection', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()