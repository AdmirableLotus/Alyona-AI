import cv2

def detect_sadness():
    cap = cv2.VideoCapture(0)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        for (x, y, w, h) in faces:
            roi = gray[y:y+h, x:x+w]
            
            # Simple sadness detection
            upper_face = roi[:h//2, :]
            lower_face = roi[h//2:, :]
            
            upper_avg = cv2.mean(upper_face)[0]
            lower_avg = cv2.mean(lower_face)[0]
            
            if upper_avg > lower_avg * 1.1:
                emotion = "SAD/HURT"
                color = (0, 0, 255)
            else:
                emotion = "NEUTRAL"
                color = (255, 255, 255)
            
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            cv2.putText(frame, emotion, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
        
        cv2.imshow('Sadness Detection', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    detect_sadness()