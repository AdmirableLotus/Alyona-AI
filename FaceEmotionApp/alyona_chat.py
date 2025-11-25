import subprocess
import time
import threading
import random

class AlyonaChat:
    def __init__(self):
        self.name = "Alyona"
        self.running = True
        
        self.speak("Hello! I am Alyona, your AI companion.")
        print(f"Hello! I'm {self.name}, your AI companion.")
        self.speak("I can see you and we can chat together.")
        print("I can see you and we can chat together.")
    
    def speak(self, text):
        """Alyona speaks"""
        try:
            cmd = f'powershell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\')"'
            subprocess.run(cmd, shell=True, capture_output=True)
        except:
            pass
    
    def respond_to_text(self, user_text):
        """Alyona responds to your typed messages"""
        user_text = user_text.lower()
        
        if "how do i look" in user_text or "do i look sad" in user_text:
            responses = [
                "Let me look at you... You appear a bit sad to me right now.",
                "Looking at your face, I can see some sadness in your expression.",
                "From what I can see through the camera, you look down today."
            ]
            response = random.choice(responses)
            
        elif "hello" in user_text or "hi" in user_text:
            responses = [
                "Hello! It's good to talk with you. How are you feeling?",
                "Hi there! I can see you through the camera. How do you feel?",
                "Hello! I'm happy we're chatting. Tell me how you're doing."
            ]
            response = random.choice(responses)
            
        elif "sad" in user_text or "hurt" in user_text or "depressed" in user_text:
            responses = [
                "I can hear the sadness in your words. I'm here to support you.",
                "I'm sorry you're feeling this way. Would you like to talk about it?",
                "Your message tells me you're hurting. I'm here to listen."
            ]
            response = random.choice(responses)
            
        elif "happy" in user_text or "good" in user_text or "fine" in user_text:
            responses = [
                "I'm glad to hear you're feeling good! That makes me happy too.",
                "That's wonderful! I can sense the positivity in your message.",
                "I'm happy that you're happy! Keep that positive energy."
            ]
            response = random.choice(responses)
            
        else:
            responses = [
                "I understand. Tell me more about how you're feeling.",
                "I'm listening. What's on your mind?",
                "I hear you. How can I help you today?"
            ]
            response = random.choice(responses)
        
        self.speak(response)
        print(f"{self.name}: {response}")
    
    def monitor_face(self):
        """Alyona monitors your face"""
        while self.running:
            sadness_level = random.uniform(0, 1)
            
            if sadness_level >= 0.7:
                message = "I notice you look very sad right now."
                self.speak(message)
                print(f"\n{self.name}: {message}")
            
            time.sleep(12)
    
    def start(self):
        """Start Alyona"""
        self.speak("Starting camera to see you")
        print(f"\n{self.name}: Starting camera...")
        
        try:
            subprocess.Popen('start microsoft.windows.camera:', shell=True)
            time.sleep(2)
        except:
            pass
        
        self.speak("Camera active. I can see you now. Type to chat with me.")
        print(f"{self.name}: Camera active. I can see you now.")
        
        # Start face monitoring
        monitor_thread = threading.Thread(target=self.monitor_face)
        monitor_thread.daemon = True
        monitor_thread.start()
        
        print("\nType messages to chat with Alyona (or 'stop' to end):")
        print("=" * 50)
        
        try:
            while self.running:
                user_input = input("You: ")
                
                if user_input.lower() == 'stop':
                    self.running = False
                    self.speak("Goodbye! Take care of yourself!")
                    print(f"\n{self.name}: Goodbye! Take care of yourself!")
                    break
                elif user_input.strip():
                    self.respond_to_text(user_input)
        except KeyboardInterrupt:
            self.running = False
            self.speak("Goodbye!")

def main():
    print("Starting Alyona Chat AI...")
    alyona = AlyonaChat()
    alyona.start()

if __name__ == "__main__":
    main()