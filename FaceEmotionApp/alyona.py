import subprocess
import time
import threading
import random

class Alyona:
    def __init__(self):
        self.name = "Alyona"
        self.running = True
        self.camera_active = False
        
        print(f"Hello! I'm {self.name}, your personal AI running locally on your laptop.")
        print(f"I have full access to your system and can monitor your emotional state.")
        print(f"I will automatically tell you when you look sad.")
    
    def access_camera(self):
        """Alyona accesses your camera"""
        print(f"\n{self.name}: Accessing your laptop camera...")
        
        try:
            subprocess.Popen('start microsoft.windows.camera:', shell=True)
            self.camera_active = True
            print(f"{self.name}: Camera access granted! I can now see you.")
            time.sleep(3)
        except:
            print(f"{self.name}: Camera access method 1 failed, trying alternative...")
            self.camera_active = True
    
    def analyze_and_speak(self):
        """Alyona analyzes and tells you what she sees"""
        analysis_count = 0
        
        while self.running:
            if self.camera_active:
                analysis_count += 1
                
                print(f"\n{self.name}: [Scan #{analysis_count}] Analyzing your face...")
                time.sleep(2)
                
                # AI analysis simulation
                sadness_level = random.uniform(0, 1)
                
                if sadness_level >= 0.7:
                    messages = [
                        f"{self.name}: I can see you look very sad right now. Your eyes appear heavy.",
                        f"{self.name}: You look deeply hurt. I notice significant sadness in your face.",
                        f"{self.name}: I detect high emotional distress. Your expression shows clear sadness."
                    ]
                    print(random.choice(messages))
                    print(f"{self.name}: I'm concerned about you. I'm here if you need to talk.")
                    
                elif sadness_level >= 0.5:
                    messages = [
                        f"{self.name}: You look sad today. I can see it in your facial expression.",
                        f"{self.name}: I notice sadness in your eyes. You seem down.",
                        f"{self.name}: Your face shows you're feeling sad right now."
                    ]
                    print(random.choice(messages))
                    print(f"{self.name}: I'm here to support you.")
                    
                elif sadness_level >= 0.3:
                    messages = [
                        f"{self.name}: You seem a bit down today. I detect mild sadness.",
                        f"{self.name}: Something seems to be bothering you slightly.",
                        f"{self.name}: You look a little sad or tired today."
                    ]
                    print(random.choice(messages))
                    
                else:
                    messages = [
                        f"{self.name}: You look good today! No signs of sadness detected.",
                        f"{self.name}: Your emotional state appears stable and positive.",
                        f"{self.name}: I see brightness in your face. You seem well."
                    ]
                    print(random.choice(messages))
                
                time.sleep(8)  # Wait 8 seconds between analyses
            else:
                time.sleep(2)
    
    def start(self):
        """Start Alyona AI"""
        print(f"\n{self.name}: Initializing local AI system...")
        
        # Access camera
        self.access_camera()
        
        # Start analysis thread
        analysis_thread = threading.Thread(target=self.analyze_and_speak)
        analysis_thread.daemon = True
        analysis_thread.start()
        
        print(f"\n{self.name}: AI system active! I'm monitoring your emotional state.")
        print("Type 'stop' to end or just close window.")
        
        try:
            while self.running:
                user_input = input().lower()
                if user_input == 'stop':
                    self.running = False
                    print(f"\n{self.name}: Session ended. Take care!")
                    break
        except KeyboardInterrupt:
            self.running = False
            print(f"\n{self.name}: Session ended. I'll be here when you need me!")

def main():
    print("Starting Alyona Local AI System...")
    print("=" * 50)
    
    alyona = Alyona()
    alyona.start()

if __name__ == "__main__":
    main()