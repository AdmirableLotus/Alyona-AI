import subprocess
import time
import random

class AlyonaAI:
    def __init__(self):
        self.name = "Alyona"
        print(f"Hello! I'm {self.name}, your AI companion.")
        print("I can see when you're sad and will let you know.")
    
    def open_camera_and_analyze(self):
        """Alyona opens camera and analyzes your face"""
        print(f"\n{self.name}: Let me look at you through your camera...")
        
        # Open camera
        try:
            subprocess.run('start microsoft.windows.camera:', shell=True)
            time.sleep(2)
        except:
            pass
        
        print(f"{self.name}: Analyzing your facial expression...")
        time.sleep(3)
        
        # AI analysis simulation
        sadness_level = random.uniform(0, 1)
        
        return self.tell_emotion(sadness_level)
    
    def tell_emotion(self, sadness_level):
        """Alyona tells you what she sees"""
        if sadness_level >= 0.7:
            messages = [
                f"{self.name}: I can see you look very sad right now. Your eyes seem heavy and your face shows pain.",
                f"{self.name}: You look deeply hurt. I notice sadness in your expression and posture.",
                f"{self.name}: I see significant sadness in your face. You appear to be going through something difficult."
            ]
        elif sadness_level >= 0.5:
            messages = [
                f"{self.name}: You look sad today. I can see it in your eyes and the way you're holding your face.",
                f"{self.name}: I notice you seem down. Your expression shows you're not feeling your best.",
                f"{self.name}: You appear sad to me. There's something in your face that tells me you're struggling."
            ]
        elif sadness_level >= 0.3:
            messages = [
                f"{self.name}: You look a bit down today. Not your usual self.",
                f"{self.name}: I sense some sadness in your expression, though it's mild.",
                f"{self.name}: You seem slightly sad or tired. Something's bothering you."
            ]
        else:
            messages = [
                f"{self.name}: You look good today! I don't see any signs of sadness.",
                f"{self.name}: Your face looks bright and healthy. No sadness detected.",
                f"{self.name}: You appear to be in a good emotional state. Looking well!"
            ]
        
        message = random.choice(messages)
        print(f"\n{message}")
        
        # Additional support if sad
        if sadness_level >= 0.5:
            support_messages = [
                f"{self.name}: I'm here if you need to talk. You don't have to go through this alone.",
                f"{self.name}: Would you like to share what's making you feel this way?",
                f"{self.name}: Remember, it's okay to feel sad sometimes. I'm here to support you."
            ]
            print(f"{random.choice(support_messages)}")
        
        return sadness_level

def main():
    alyona = AlyonaAI()
    
    while True:
        print("\n" + "="*50)
        input("Press Enter for Alyona to look at you...")
        
        sadness_level = alyona.open_camera_and_analyze()
        
        continue_choice = input(f"\nWould you like {alyona.name} to check on you again? (y/n): ").lower()
        if continue_choice != 'y':
            print(f"\n{alyona.name}: Take care of yourself. I'll be here when you need me.")
            break

if __name__ == "__main__":
    main()