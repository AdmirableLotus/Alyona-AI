import sys

class SadnessAI:
    def __init__(self):
        self.sadness_keywords = {
            'facial': ['frown', 'droopy', 'tired', 'heavy', 'sad', 'crying', 'tears', 'down'],
            'emotional': ['hurt', 'pain', 'upset', 'depressed', 'lonely', 'empty', 'hopeless', 'broken'],
            'physical': ['slouching', 'withdrawn', 'avoiding', 'head down', 'slumped']
        }
    
    def analyze_sadness(self, description):
        description = description.lower()
        sadness_score = 0
        detected_signs = []
        
        for category, keywords in self.sadness_keywords.items():
            for keyword in keywords:
                if keyword in description:
                    sadness_score += 0.15
                    detected_signs.append(f"{category}: {keyword}")
        
        return min(sadness_score, 1.0), detected_signs
    
    def get_status(self, score):
        if score >= 0.7:
            return "SEVERE EMOTIONAL DISTRESS - ALERT"
        elif score >= 0.5:
            return "MODERATE SADNESS DETECTED"
        elif score >= 0.3:
            return "MILD SADNESS/CONCERN"
        else:
            return "NEUTRAL/STABLE STATE"

def main():
    ai = SadnessAI()
    
    print("VIDEO SADNESS DETECTION AI")
    print("=" * 40)
    print("Describe what you see in your video/mirror:")
    print("Type 'quit' to exit\n")
    
    while True:
        user_input = input("Describe your appearance/feelings: ")
        
        if user_input.lower() == 'quit':
            break
        
        score, signs = ai.analyze_sadness(user_input)
        status = ai.get_status(score)
        
        print(f"\nAI ANALYSIS:")
        print(f"Sadness Score: {score:.2f}/1.0")
        print(f"Status: {status}")
        
        if signs:
            print(f"Detected: {', '.join(signs)}")
        
        if score >= 0.5:
            print("RECOMMENDATION: Consider talking to someone you trust")
        
        print("-" * 40)

if __name__ == "__main__":
    main()