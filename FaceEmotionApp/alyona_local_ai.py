import cv2
import numpy as np
import time
import threading

class AlyonaLocalAI:
    def __init__(self):
        self.name = "Alyona"
        self.running = False
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
        self.smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_smile.xml')
        
        print(f"Hello! I'm {self.name}, your local AI running on your laptop.")
        print("I have full access to your camera and can see when you're sad.")
        print("Starting camera access...")
    
    def analyze_sadness(self, frame):
        """Alyona analyzes your face for sadness in real-time"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
        
        for (x, y, w, h) in faces:
            roi_gray = gray[y:y+h, x:x+w]
            roi_color = frame[y:y+h, x:x+w]
            
            # Detect facial features
            eyes = self.eye_cascade.detectMultiScale(roi_gray, 1.1, 3)
            smiles = self.smile_cascade.detectMultiScale(roi_gray, 1.8, 20)
            
            # Analyze face for sadness
            face_height = h
            upper_face = roi_gray[:face_height//2, :]
            lower_face = roi_gray[face_height//2:, :]
            
            upper_brightness = np.mean(upper_face)
            lower_brightness = np.mean(lower_face)
            brightness_ratio = upper_brightness / (lower_brightness + 1)
            
            # Calculate sadness score
            sadness_score = 0
            
            # No smile = potential sadness
            if len(smiles) == 0:
                sadness_score += 0.4
            
            # Brightness pattern analysis
            if brightness_ratio > 1.1:
                sadness_score += 0.3
            
            # Eye analysis
            if len(eyes) >= 2:
                eye_positions = [eye[1] for eye in eyes]
                avg_eye_pos = np.mean(eye_positions) / face_height
                if avg_eye_pos > 0.35:  # Eyes appear droopy
                    sadness_score += 0.3
            
            return min(sadness_score, 1.0), (x, y, w, h)
        
        return 0, None
    
    def speak_observation(self, sadness_score):
        """Alyona tells you what she observes"""
        if sadness_score >= 0.7:
            print(f"\n{self.name}: I can see you look very sad right now. Your facial expression shows deep sadness.")
        elif sadness_score >= 0.5:
            print(f"\n{self.name}: You look sad. I notice it in your eyes and facial expression.")
        elif sadness_score >= 0.3:
            print(f"\n{self.name}: You seem a bit down today. I can sense some sadness.")
        elif sadness_score < 0.1:
            print(f"\n{self.name}: You look good! No signs of sadness detected.")
    
    def run_camera_ai(self):
        """Run Alyona's camera AI"""
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print(f"{self.name}: Cannot access your camera. Please check camera permissions.")
            return
        
        print(f"{self.name}: Camera connected! I'm now watching and analyzing your emotions.")
        print("Press 'q' to stop Alyona")
        
        last_analysis_time = 0
        
        while self.running:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Analyze every 3 seconds
            current_time = time.time()
            if current_time - last_analysis_time > 3:
                sadness_score, face_coords = self.analyze_sadness(frame)
                
                if face_coords:
                    self.speak_observation(sadness_score)
                    last_analysis_time = current_time
            
            # Draw face detection
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
            
            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                cv2.putText(frame, f"{self.name} AI", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
            
            cv2.imshow(f'{self.name} Local AI - Camera Feed', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
        print(f"\n{self.name}: Camera session ended. I'm still here if you need me.")
    
    def start(self):
        """Start Alyona AI"""
        self.running = True
        try:
            self.run_camera_ai()
        except Exception as e:
            print(f"{self.name}: Error accessing camera: {e}")
            print("Make sure your camera is connected and not being used by another application.")

def main():
    alyona = AlyonaLocalAI()
    
    print("\nStarting Alyona's local AI with camera access...")
    print("Alyona will automatically tell you when you look sad.")
    
    input("Press Enter to start Alyona...")
    alyona.start()

if __name__ == "__main__":
    main()