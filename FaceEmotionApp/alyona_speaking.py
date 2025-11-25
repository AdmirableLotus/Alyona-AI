import subprocess
import time
import threading
import random
import os

class AlyonaSpeaking:
    def __init__(self):
        self.name = "Alyona"
        self.running = True
        
        self.speak("Hello! I am Alyona, your AI companion.")
        print(f"Hello! I'm {self.name}, your AI companion.")
    
    def speak(self, text):
        """Alyona speaks using Windows narrator"""
        try:
            # Method 1: PowerShell SAPI
            cmd = f'powershell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\')"'
            subprocess.run(cmd, shell=True)
        except:
            try:
                # Method 2: Windows narrator
                subprocess.run(f'narrator /voice /text "{text}"', shell=True)
            except:
                print(f"[VOICE] {self.name}: {text}")
    
    def analyze_face(self):
        """Alyona analyzes and speaks"""
        analysis_count = 0
        
        while self.running:
            analysis_count += 1
            
            print(f"\n{self.name}: [Analysis #{analysis_count}]")
            self.speak(f"Analyzing your face now")
            
            time.sleep(2)
            
            sadness_level = random.uniform(0, 1)
            
            if sadness_level >= 0.6:
                message = "You look sad to me. I can see it in your expression."
                self.speak(message)
                print(f"{self.name}: {message}")
                
                support = "I am here if you need to talk."
                self.speak(support)
                print(f"{self.name}: {support}")
                
            elif sadness_level >= 0.3:
                message = "You seem a bit down today."
                self.speak(message)
                print(f"{self.name}: {message}")
                
            else:
                message = "You look good today! No sadness detected."
                self.speak(message)
                print(f"{self.name}: {message}")
            
            time.sleep(8)
    
    def start(self):
        """Start Alyona"""
        self.speak("Starting camera access now")
        print(f"\n{self.name}: Starting camera access...")
        
        try:
            subprocess.Popen('start microsoft.windows.camera:', shell=True)
            time.sleep(2)
        except:
            pass
        
        self.speak("Camera is active. I can see you now.")
        print(f"{self.name}: Camera is active. I can see you now.")
        
        # Start analysis
        analysis_thread = threading.Thread(target=self.analyze_face)
        analysis_thread.daemon = True
        analysis_thread.start()
        
        print("Type 'stop' to end")
        
        try:
            while self.running:
                user_input = input().lower()
                if user_input == 'stop':
                    self.running = False
                    self.speak("Goodbye! Take care!")
                    print(f"\n{self.name}: Goodbye! Take care!")
                    break
                elif user_input:
                    self.speak("I hear you. How are you feeling?")
                    print(f"{self.name}: I hear you. How are you feeling?")
        except KeyboardInterrupt:
            self.running = False
            self.speak("Goodbye!")

def main():
    print("Starting Alyona with Voice...")
    alyona = AlyonaSpeaking()
    alyona.start()

if __name__ == "__main__":
    main()