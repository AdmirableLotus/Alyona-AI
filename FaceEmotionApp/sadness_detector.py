import cv2
import numpy as np

class SadnessDetector:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
        self.smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
        self.sadness_history = []
    
    def detect_sadness(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
        
        for (x, y, w, h) in faces:
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = frame[y:y+h, x:x+w]
            
            # Detect facial features
            eyes = self.eye_cascade.detectMultiScale(roi_gray, 1.1, 3)
            smiles = self.smile_cascade.detectMultiScale(roi_gray, 1.8, 20)
            
            # Analyze face regions for sadness indicators
            face_height = h
            upper_face = roi_gray[:face_height//2, :]
            lower_face = roi_gray[face_height//2:, :]
            
            # Calculate sadness indicators
            upper_brightness = np.mean(upper_face)
            lower_brightness = np.mean(lower_face)
            brightness_ratio = upper_brightness / (lower_brightness + 1)
            
            # Eye droop detection (sad eyes tend to be lower)
            eye_droop = 0
            if len(eyes) >= 2:
                eye_y_positions = [eye[1] for eye in eyes]
                eye_droop = np.mean(eye_y_positions) / face_height
            
            # Sadness scoring
            sadness_score = 0
            
            # No smile detected
            if len(smiles) == 0:
                sadness_score += 0.3
            
            # Brightness pattern (sad faces often have shadow patterns)
            if brightness_ratio > 1.05:
                sadness_score += 0.2
            
            # Eye position (droopy eyes)
            if eye_droop > 0.3:
                sadness_score += 0.2
            
            # Face aspect ratio (sad faces can appear longer)
            face_ratio = h / w
            if face_ratio > 1.3:
                sadness_score += 0.1
            
            # Determine emotion
            emotion = "Neutral"
            color = (255, 255, 255)
            
            if len(smiles) > 0:
                emotion = "Happy"
                color = (0, 255, 0)
                sadness_score = 0
            elif sadness_score > 0.4:
                emotion = "Sad/Emotionally Hurt"
                color = (0, 0, 255)
            elif sadness_score > 0.2:
                emotion = "Concerned"
                color = (0, 165, 255)
            
            # Track sadness over time
            self.sadness_history.append(sadness_score)
            if len(self.sadness_history) > 30:  # Keep last 30 frames
                self.sadness_history.pop(0)
            
            avg_sadness = np.mean(self.sadness_history)
            
            # Draw results
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            cv2.putText(frame, f"{emotion}", (x, y-30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
            cv2.putText(frame, f"Sadness: {sadness_score:.2f}", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
            
            # Alert for sustained sadness
            if avg_sadness > 0.3:
                cv2.putText(frame, "EMOTIONAL DISTRESS DETECTED", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        
        return frame

def main():
    detector = SadnessDetector()
    cap = cv2.VideoCapture(0)
    
    print("Sadness Detection Active")
    print("To test sadness detection:")
    print("- Look down slightly")
    print("- Relax facial muscles") 
    print("- Avoid smiling")
    print("- Let your face show natural sadness")
    print("Press 'q' to quit")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        frame = detector.detect_sadness(frame)
        
        cv2.putText(frame, "Sadness Detection - Press 'q' to quit", (10, frame.shape[0]-10), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        cv2.imshow('Sadness Detection', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()