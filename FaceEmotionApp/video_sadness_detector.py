import sys
import os

# Pure Python sadness detection without OpenCV dependencies
class VideoSadnessDetector:
    def __init__(self):
        self.sadness_indicators = {
            'facial_expression': 0,
            'body_language': 0,
            'voice_tone': 0,
            'behavioral_patterns': 0
        }
    
    def analyze_frame(self, description):
        """Analyze user description of their current state"""
        sadness_score = 0
        indicators = []
        
        description = description.lower()
        
        # Facial expression indicators
        sad_face_words = ['frown', 'down', 'droopy', 'tired', 'heavy', 'sad', 'crying', 'tears']
        for word in sad_face_words:
            if word in description:
                sadness_score += 0.2
                indicators.append(f"Facial: {word}")
        
        # Emotional state words
        emotional_words = ['hurt', 'pain', 'upset', 'depressed', 'lonely', 'empty', 'hopeless']
        for word in emotional_words:
            if word in description:
                sadness_score += 0.3
                indicators.append(f"Emotional: {word}")
        
        # Physical indicators
        physical_words = ['slouching', 'head down', 'avoiding eye contact', 'withdrawn']
        for word in physical_words:
            if word in description:
                sadness_score += 0.2
                indicators.append(f"Physical: {word}")
        
        return min(sadness_score, 1.0), indicators
    
    def get_emotion_level(self, score):
        if score >= 0.7:
            return "SEVERE EMOTIONAL DISTRESS", "🔴"
        elif score >= 0.5:
            return "MODERATE SADNESS", "🟡"
        elif score >= 0.3:
            return "MILD CONCERN", "🟠"
        else:
            return "NEUTRAL/STABLE", "🟢"

def main():
    detector = VideoSadnessDetector()
    
    print("🎥 VIDEO-BASED SADNESS DETECTION SYSTEM")
    print("=" * 50)
    print("Since camera access isn't available, describe what you see in your video/mirror:")
    print("Examples:")
    print("- 'I look sad, my face is droopy'")
    print("- 'I feel hurt and my eyes look tired'")
    print("- 'I'm crying and feel empty inside'")
    print("- 'I look normal and feel okay'")
    print("\nType 'quit' to exit")
    print("-" * 50)
    
    session_history = []
    
    while True:
        description = input("\n📹 Describe your current appearance/state: ")
        
        if description.lower() == 'quit':
            break
        
        score, indicators = detector.analyze_frame(description)
        emotion_level, emoji = detector.get_emotion_level(score)
        
        session_history.append(score)
        
        print(f"\n🤖 AI ANALYSIS:")
        print(f"   Sadness Score: {score:.2f}/1.0")
        print(f"   Status: {emotion_level} {emoji}")
        
        if indicators:
            print(f"   Detected Indicators: {', '.join(indicators)}")
        
        # Session average
        if len(session_history) > 1:
            avg_score = sum(session_history) / len(session_history)
            avg_emotion, avg_emoji = detector.get_emotion_level(avg_score)
            print(f"   Session Average: {avg_score:.2f} - {avg_emotion} {avg_emoji}")
        
        # Recommendations
        if score >= 0.5:
            print(f"\n💡 RECOMMENDATION:")
            print(f"   Consider reaching out to someone you trust or a mental health professional.")
        elif score >= 0.3:
            print(f"\n💡 SUGGESTION:")
            print(f"   Take some time for self-care activities you enjoy.")

if __name__ == "__main__":
    main()