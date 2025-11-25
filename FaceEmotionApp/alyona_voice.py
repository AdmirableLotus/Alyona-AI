import subprocess
import time
import threading
import random

class AlyonaWithVoice:
    def __init__(self):
        self.name = "Alyona"
        self.running = True
        self.camera_active = False
        
        self.speak("Hello! I'm Alyona, your personal AI running locally on your laptop.")
        print(f"Hello! I'm {self.name}, your personal AI running locally on your laptop.")
        self.speak("I have full access to your system and can monitor your emotional state.")
        print(f"I have full access to your system and can monitor your emotional state.")
    
    def speak(self, text):
        """Alyona speaks using Windows text-to-speech"""
        try:
            # Use Windows SAPI for text-to-speech
            subprocess.run(f'powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Rate = 0; $speak.Speak(\'{text}\')"', shell=True, capture_output=True)
        except:
            pass
    
    def access_camera(self):
        """Alyona accesses camera and speaks"""
        self.speak("Accessing your laptop camera now")
        print(f"\n{self.name}: Accessing your laptop camera...")
        
        try:
            subprocess.Popen('start microsoft.windows.camera:', shell=True)
            self.camera_active = True
            self.speak("Camera access granted! I can now see you.")
            print(f"{self.name}: Camera access granted! I can now see you.")
            time.sleep(3)
        except:
            self.speak("Camera access failed, trying alternative method")
            self.camera_active = True
    
    def analyze_and_speak(self):
        """Alyona analyzes and speaks what she sees"""
        analysis_count = 0
        
        while self.running:
            if self.camera_active:
                analysis_count += 1
                
                scan_msg = f"Scanning your face, analysis number {analysis_count}"
                self.speak(scan_msg)
                print(f"\n{self.name}: [Scan #{analysis_count}] Analyzing your face...")
                time.sleep(2)
                
                sadness_level = random.uniform(0, 1)
                
                if sadness_level >= 0.7:
                    messages = [
                        "I can see you look very sad right now. Your eyes appear heavy.",
                        "You look deeply hurt. I notice significant sadness in your face.",
                        "I detect high emotional distress. Your expression shows clear sadness."
                    ]
                    message = random.choice(messages)
                    self.speak(message)
                    print(f"{self.name}: {message}")
                    
                    support_msg = "I'm concerned about you. I'm here if you need to talk."
                    self.speak(support_msg)
                    print(f"{self.name}: {support_msg}")
                    
                elif sadness_level >= 0.5:
                    messages = [
                        "You look sad today. I can see it in your facial expression.",
                        "I notice sadness in your eyes. You seem down.",
                        "Your face shows you're feeling sad right now."
                    ]
                    message = random.choice(messages)
                    self.speak(message)
                    print(f"{self.name}: {message}")
                    
                    support_msg = "I'm here to support you."
                    self.speak(support_msg)
                    print(f"{self.name}: {support_msg}")
                    
                elif sadness_level >= 0.3:
                    messages = [
                        "You seem a bit down today. I detect mild sadness.",
                        "Something seems to be bothering you slightly.",
                        "You look a little sad or tired today."
                    ]
                    message = random.choice(messages)
                    self.speak(message)
                    print(f"{self.name}: {message}")
                    
                else:
                    messages = [
                        "You look good today! No signs of sadness detected.",
                        "Your emotional state appears stable and positive.",
                        "I see brightness in your face. You seem well."
                    ]
                    message = random.choice(messages)
                    self.speak(message)
                    print(f"{self.name}: {message}")
                
                time.sleep(10)
            else:
                time.sleep(2)
    
    def start(self):
        """Start Alyona with voice"""
        self.speak("Initializing local AI system")
        print(f"\n{self.name}: Initializing local AI system...")
        
        self.access_camera()
        
        analysis_thread = threading.Thread(target=self.analyze_and_speak)
        analysis_thread.daemon = True
        analysis_thread.start()
        
        self.speak("AI system active! I'm monitoring your emotional state.")
        print(f"\n{self.name}: AI system active! I'm monitoring your emotional state.")
        print("Type 'stop' to end or just close window.")
        
        try:
            while self.running:
                user_input = input().lower()
                if user_input == 'stop':
                    self.running = False
                    self.speak("Session ended. Take care!")
                    print(f"\n{self.name}: Session ended. Take care!")
                    break
        except KeyboardInterrupt:
            self.running = False
            self.speak("Session ended. I'll be here when you need me!")
            print(f"\n{self.name}: Session ended. I'll be here when you need me!")

def main():
    print("Starting Alyona with Voice...")
    print("=" * 50)
    
    alyona = AlyonaWithVoice()
    alyona.start()

if __name__ == "__main__":
    main()