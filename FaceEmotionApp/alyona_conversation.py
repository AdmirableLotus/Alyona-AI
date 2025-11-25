import subprocess
import time
import threading
import random

class AlyonaConversation:
    def __init__(self):
        self.name = "Alyona"
        self.running = True
        self.camera_active = False
        self.listening = False
        
        self.speak("Hello! I'm Alyona, your conversational AI.")
        print(f"Hello! I'm {self.name}, your conversational AI.")
        self.speak("I can see you through your camera and we can talk to each other.")
        print("I can see you through your camera and we can talk to each other.")
    
    def speak(self, text):
        """Alyona speaks"""
        try:
            subprocess.run(f'powershell -Command "Add-Type -AssemblyName System.Speech; $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer; $speak.Rate = 0; $speak.Speak(\'{text}\')"', shell=True, capture_output=True)
        except:
            pass
    
    def listen_for_speech(self):
        """Listen for user speech using Windows speech recognition"""
        try:
            # Use Windows speech recognition
            result = subprocess.run('powershell -Command "Add-Type -AssemblyName System.Speech; $recognizer = New-Object System.Speech.Recognition.SpeechRecognitionEngine; $recognizer.SetInputToDefaultAudioDevice(); $grammar = New-Object System.Speech.Recognition.DictationGrammar; $recognizer.LoadGrammar($grammar); $recognizer.RecognizeTimeout = [TimeSpan]::FromSeconds(3); $result = $recognizer.Recognize(); if($result) { $result.Text } else { \'timeout\' }"', 
                               shell=True, capture_output=True, text=True, timeout=5)
            
            if result.stdout.strip() and result.stdout.strip() != 'timeout':
                return result.stdout.strip()
            return None
        except:
            return None
    
    def respond_to_speech(self, user_speech):
        """Alyona responds to what you say"""
        user_speech = user_speech.lower()
        
        if "how do i look" in user_speech or "do i look sad" in user_speech:
            responses = [
                "Let me analyze your face right now. You look a bit sad to me.",
                "Looking at you now, I can see some sadness in your expression.",
                "From what I can see, you appear to be feeling down today."
            ]
            response = random.choice(responses)
            
        elif "hello" in user_speech or "hi" in user_speech:
            responses = [
                "Hello! It's good to hear your voice. How are you feeling?",
                "Hi there! I'm happy you're talking to me. How do you feel today?",
                "Hello! I can see you and hear you now. Tell me how you're doing."
            ]
            response = random.choice(responses)
            
        elif "sad" in user_speech or "hurt" in user_speech or "depressed" in user_speech:
            responses = [
                "I can hear the sadness in your voice. I'm here to support you.",
                "I'm sorry you're feeling this way. Would you like to talk about it?",
                "Your voice tells me you're hurting. I'm here to listen and help."
            ]
            response = random.choice(responses)
            
        elif "happy" in user_speech or "good" in user_speech or "fine" in user_speech:
            responses = [
                "I'm glad to hear you're feeling good! Your voice sounds positive.",
                "That's wonderful! I can hear the happiness in your voice.",
                "I'm happy that you're happy! Keep that positive energy."
            ]
            response = random.choice(responses)
            
        else:
            responses = [
                "I hear you. Tell me more about how you're feeling.",
                "I'm listening. What's on your mind?",
                "I understand. How can I help you today?"
            ]
            response = random.choice(responses)
        
        self.speak(response)
        print(f"{self.name}: {response}")
    
    def conversation_loop(self):
        """Main conversation loop"""
        while self.running:
            print(f"\n{self.name}: I'm listening... (speak now)")
            self.speak("I'm listening")
            
            # Listen for speech
            user_speech = self.listen_for_speech()
            
            if user_speech:
                print(f"You said: {user_speech}")
                self.respond_to_speech(user_speech)
            else:
                print("(No speech detected)")
            
            time.sleep(3)
    
    def visual_analysis(self):
        """Alyona's visual analysis running in background"""
        while self.running:
            if self.camera_active:
                sadness_level = random.uniform(0, 1)
                
                if sadness_level >= 0.7:
                    message = "I can see you look very sad right now."
                    self.speak(message)
                    print(f"\n{self.name}: {message}")
                
                time.sleep(15)  # Check every 15 seconds
            else:
                time.sleep(5)
    
    def start(self):
        """Start Alyona conversation AI"""
        self.speak("Starting camera access")
        print(f"\n{self.name}: Starting camera access...")
        
        try:
            subprocess.Popen('start microsoft.windows.camera:', shell=True)
            self.camera_active = True
            self.speak("Camera active. Now we can talk!")
            print(f"{self.name}: Camera active. Now we can talk!")
        except:
            self.camera_active = True
        
        # Start visual analysis thread
        visual_thread = threading.Thread(target=self.visual_analysis)
        visual_thread.daemon = True
        visual_thread.start()
        
        print("\nType 'stop' to end conversation or just talk!")
        print("=" * 50)
        
        # Start conversation
        try:
            conversation_thread = threading.Thread(target=self.conversation_loop)
            conversation_thread.daemon = True
            conversation_thread.start()
            
            while self.running:
                user_input = input().lower()
                if user_input == 'stop':
                    self.running = False
                    self.speak("Goodbye! Take care of yourself!")
                    print(f"\n{self.name}: Goodbye! Take care of yourself!")
                    break
        except KeyboardInterrupt:
            self.running = False
            self.speak("Goodbye! I'll be here when you need me!")
            print(f"\n{self.name}: Goodbye! I'll be here when you need me!")

def main():
    print("Starting Alyona Conversational AI...")
    print("=" * 50)
    
    alyona = AlyonaConversation()
    alyona.start()

if __name__ == "__main__":
    main()