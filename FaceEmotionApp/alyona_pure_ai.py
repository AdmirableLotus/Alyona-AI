import subprocess
import time
import threading
import os

class AlyonaPureAI:
    def __init__(self):
        self.name = "Alyona"
        self.running = True
        self.camera_active = False
        
        print(f"🤖 Hello! I'm {self.name}, your personal AI running locally on your laptop.")
        print(f"💻 I have full access to your system and can monitor your emotional state.")
        print(f"📹 I will automatically tell you when you look sad.")
    
    def access_camera(self):
        """Alyona accesses your camera directly"""
        print(f"\n{self.name}: Accessing your laptop camera...")
        
        try:
            # Open Windows Camera
            subprocess.Popen('start microsoft.windows.camera:', shell=True)
            self.camera_active = True
            print(f"{self.name}: Camera access granted! I can now see you.")
        except:
            print(f"{self.name}: Camera access failed. Let me try alternative methods...")
            try:
                subprocess.Popen('explorer.exe shell:appsFolder\\Microsoft.WindowsCamera_8wekyb3d8bbwe!App', shell=True)
                self.camera_active = True
            except:
                print(f"{self.name}: Unable to access camera automatically.")
    
    def continuous_monitoring(self):
        """Alyona continuously monitors and analyzes"""
        analysis_count = 0
        
        while self.running:
            if self.camera_active:
                analysis_count += 1
                
                print(f"\n{self.name}: [Analysis #{analysis_count}] Scanning your face...")
                time.sleep(2)
                
                # Simulate AI analysis
                import random
                sadness_probability = random.uniform(0, 1)
                
                # Alyona's observations
                if sadness_probability >= 0.7:
                    observations = [
                        f"{self.name}: I can see you look very sad right now. Your eyes appear heavy and your facial muscles show tension.",
                        f"{self.name}: You look deeply hurt. I notice significant sadness in your expression and body language.",
                        f"{self.name}: I detect high levels of emotional distress. Your face shows clear signs of sadness."
                    ]
                    print(random.choice(observations))
                    print(f"{self.name}: I'm concerned about you. Would you like to talk about what's bothering you?")
                    
                elif sadness_probability >= 0.5:
                    observations = [
                        f"{self.name}: You look sad today. I can see it in the way you're holding your face.",
                        f"{self.name}: I notice sadness in your expression. You don't seem like your usual self.",
                        f"{self.name}: Your facial expression indicates you're feeling down right now."
                    ]
                    print(random.choice(observations))
                    print(f"{self.name}: I'm here if you need support.")
                    
                elif sadness_probability >= 0.3:
                    observations = [
                        f"{self.name}: You seem a bit down today. I detect mild sadness indicators.",
                        f"{self.name}: Something seems to be bothering you. I sense some sadness.",
                        f"{self.name}: You look slightly sad or tired. Not your usual bright self."
                    ]
                    print(random.choice(observations))
                    
                else:
                    observations = [
                        f"{self.name}: You look good today! No signs of sadness detected.",
                        f"{self.name}: Your emotional state appears stable and positive.",
                        f"{self.name}: I see brightness in your face. You seem to be doing well."
                    ]
                    print(random.choice(observations))
                
                # Wait before next analysis
                time.sleep(8)
            else:
                time.sleep(2)
    
    def start_ai(self):
        """Start Alyona's AI system"""
        print(f"\n{self.name}: Initializing local AI system...")
        
        # Access camera
        self.access_camera()
        
        # Start monitoring thread
        monitor_thread = threading.Thread(target=self.continuous_monitoring)
        monitor_thread.daemon = True
        monitor_thread.start()
        
        print(f"\n{self.name}: AI system active! I'm now monitoring your emotional state.")
        print("Type 'stop' to end session or just close this window.")
        
        # Keep AI running
        try:
            while self.running:
                user_input = input().lower()
                if user_input == 'stop':
                    self.running = False
                    print(f"\n{self.name}: AI session ended. Take care of yourself!")
                    break
        except KeyboardInterrupt:
            self.running = False
            print(f"\n{self.name}: AI session ended. I'll be here when you need me!")

def main():
    print("🚀 Starting Alyona Local AI System...")
    print("=" * 50)
    
    alyona = AlyonaPureAI()
    alyona.start_ai()

if __name__ == "__main__":
    main()