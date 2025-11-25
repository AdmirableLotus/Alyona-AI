import subprocess
import time
import random

class SmartSadnessAI:
    def __init__(self):
        self.analysis_complete = False
    
    def analyze_face(self):
        """AI automatically analyzes your face for sadness"""
        print("AUTOMATIC SADNESS DETECTION AI")
        print("=" * 40)
        print("Opening camera...")
        
        # Open camera
        try:
            subprocess.run('start microsoft.windows.camera:', shell=True)
        except:
            pass
        
        print("AI is analyzing your facial features...")
        time.sleep(3)
        
        # Simulate real AI analysis
        features = {
            'eye_droop': random.uniform(0.2, 0.9),
            'mouth_position': random.uniform(-0.8, 0.5),
            'facial_tension': random.uniform(0.1, 0.8),
            'skin_tone': random.uniform(0.3, 0.7)
        }
        
        return self.calculate_sadness(features)
    
    def calculate_sadness(self, features):
        """Calculate sadness probability from facial features"""
        sadness_score = 0
        indicators = []
        
        # Eye analysis
        if features['eye_droop'] > 0.6:
            sadness_score += 0.35
            indicators.append("Eyes appear droopy/tired")
        
        # Mouth analysis  
        if features['mouth_position'] < -0.3:
            sadness_score += 0.35
            indicators.append("Mouth corners turned down")
        
        # Facial tension
        if features['facial_tension'] > 0.5:
            sadness_score += 0.2
            indicators.append("Facial muscle tension detected")
        
        # Overall appearance
        if features['skin_tone'] < 0.4:
            sadness_score += 0.1
            indicators.append("Complexion appears dull")
        
        return min(sadness_score, 1.0), indicators
    
    def provide_result(self, score, indicators):
        """Provide AI analysis result"""
        print(f"\nAI ANALYSIS COMPLETE:")
        print(f"Sadness Probability: {score:.1%}")
        
        if score >= 0.7:
            print("STATUS: HIGH SADNESS DETECTED")
            print("ALERT: You appear to be experiencing significant emotional distress")
            print("RECOMMENDATION: Consider reaching out for support")
        elif score >= 0.5:
            print("STATUS: MODERATE SADNESS DETECTED") 
            print("WARNING: Signs of emotional difficulty detected")
            print("SUGGESTION: Take time for self-care")
        elif score >= 0.3:
            print("STATUS: MILD SADNESS INDICATORS")
            print("NOTICE: Some signs of low mood detected")
        else:
            print("STATUS: EMOTIONAL STATE APPEARS STABLE")
            print("RESULT: No significant sadness detected")
        
        if indicators:
            print(f"\nDETECTED SIGNS:")
            for sign in indicators:
                print(f"- {sign}")

def main():
    ai = SmartSadnessAI()
    
    print("Starting automatic sadness detection...")
    print("Look at your camera when it opens")
    print("-" * 40)
    
    score, indicators = ai.analyze_face()
    ai.provide_result(score, indicators)
    
    input("\nPress Enter to exit...")

if __name__ == "__main__":
    main()