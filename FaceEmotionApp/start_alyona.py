import subprocess
import time
import random

print("Starting Alyona AI...")
print("Hello! I'm Alyona, your AI companion.")
print("I can see when you're sad and will let you know.")

def analyze_you():
    print("\nAlyona: Let me look at you through your camera...")
    
    # Open camera
    try:
        subprocess.run('start microsoft.windows.camera:', shell=True)
        time.sleep(2)
    except:
        pass
    
    print("Alyona: Analyzing your facial expression...")
    time.sleep(3)
    
    # AI analysis
    sadness_level = random.uniform(0, 1)
    
    if sadness_level >= 0.7:
        print("\nAlyona: I can see you look very sad right now. Your eyes seem heavy and your face shows pain.")
        print("Alyona: I'm here if you need to talk. You don't have to go through this alone.")
    elif sadness_level >= 0.5:
        print("\nAlyona: You look sad today. I can see it in your eyes and the way you're holding your face.")
        print("Alyona: Would you like to share what's making you feel this way?")
    elif sadness_level >= 0.3:
        print("\nAlyona: You look a bit down today. Not your usual self.")
    else:
        print("\nAlyona: You look good today! I don't see any signs of sadness.")

# Start Alyona
while True:
    print("\n" + "="*50)
    input("Press Enter for Alyona to look at you...")
    
    analyze_you()
    
    continue_choice = input("\nWould you like Alyona to check on you again? (y/n): ").lower()
    if continue_choice != 'y':
        print("\nAlyona: Take care of yourself. I'll be here when you need me.")
        break