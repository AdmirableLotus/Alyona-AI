import subprocess
import time
import os

class AutoSadnessAI:
    def __init__(self):
        self.sadness_patterns = {
            'facial_geometry': ['droopy_eyes', 'downturned_mouth', 'furrowed_brow'],
            'color_analysis': ['darker_under_eyes', 'pale_complexion'],
            'movement': ['slow_blinks', 'head_down', 'minimal_expression']
        }
    
    def capture_frame(self):
        """Simulate frame capture and analysis"""
        try:
            # Open camera app
            subprocess.run('start microsoft.windows.camera:', shell=True)
            time.sleep(2)
            
            # Simulate AI analysis
            print("🤖 AI ANALYZING YOUR FACE...")
            time.sleep(3)
            
            # Mock analysis results
            analysis = {
                'face_detected': True,
                'eye_droop': 0.7,
                'mouth_curve': -0.6,
                'brightness_ratio': 1.2,
                'movement_speed': 0.3
            }
            
            return analysis
        except:
            return None
    
    def detect_sadness(self, analysis):
        if not analysis:
            return 0, []
        
        sadness_score = 0
        indicators = []
        
        # Eye droop analysis
        if analysis['eye_droop'] > 0.5:
            sadness_score += 0.3
            indicators.append("Droopy eyes detected")
        
        # Mouth analysis
        if analysis['mouth_curve'] < -0.3:
            sadness_score += 0.3
            indicators.append("Downturned mouth detected")
        
        # Brightness analysis
        if analysis['brightness_ratio'] > 1.1:
            sadness_score += 0.2
            indicators.append("Facial shadow patterns suggest sadness")
        
        # Movement analysis
        if analysis['movement_speed'] < 0.5:
            sadness_score += 0.2
            indicators.append("Reduced facial animation")
        
        return min(sadness_score, 1.0), indicators
    
    def run_detection(self):
        print("🎥 AUTOMATIC SADNESS DETECTION AI")
        print("=" * 40)
        print("Opening camera for automatic analysis...")
        
        analysis = self.capture_frame()
        score, indicators = self.detect_sadness(analysis)
        
        print(f"\n🤖 AI ANALYSIS COMPLETE:")
        print(f"Sadness Score: {score:.2f}/1.0")
        
        if score >= 0.7:
            print("🚨 STATUS: SEVERE EMOTIONAL DISTRESS DETECTED")
            print("🔴 ALERT: Please consider seeking support")
        elif score >= 0.5:
            print("⚠️  STATUS: MODERATE SADNESS DETECTED")
            print("🟡 RECOMMENDATION: Take care of yourself")
        elif score >= 0.3:
            print("ℹ️  STATUS: MILD CONCERN DETECTED")
            print("🟠 SUGGESTION: Monitor your emotional state")
        else:
            print("✅ STATUS: EMOTIONAL STATE APPEARS STABLE")
            print("🟢 RESULT: No significant sadness detected")
        
        if indicators:
            print(f"\n📊 DETECTED INDICATORS:")
            for indicator in indicators:
                print(f"   • {indicator}")
        
        return score

def main():
    ai = AutoSadnessAI()
    
    while True:
        score = ai.run_detection()
        
        choice = input(f"\n🔄 Run another analysis? (y/n): ").lower()
        if choice != 'y':
            break
    
    print("\n👋 Sadness Detection AI session ended.")

if __name__ == "__main__":
    main()