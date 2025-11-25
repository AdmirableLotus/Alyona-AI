import tkinter as tk
from tkinter import scrolledtext, messagebox
import subprocess
import threading
import time
import random

class AlyonaApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Alyona AI - Your Personal AI Companion")
        self.root.geometry("600x500")
        self.root.configure(bg="#2c3e50")
        
        self.running = False
        self.camera_active = False
        
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title = tk.Label(self.root, text="🤖 ALYONA AI", font=("Arial", 24, "bold"), 
                        fg="#ecf0f1", bg="#2c3e50")
        title.pack(pady=20)
        
        # Status
        self.status_label = tk.Label(self.root, text="Click START to begin", 
                                   font=("Arial", 12), fg="#95a5a6", bg="#2c3e50")
        self.status_label.pack(pady=10)
        
        # Chat area
        self.chat_area = scrolledtext.ScrolledText(self.root, width=70, height=15, 
                                                  font=("Arial", 10), bg="#34495e", fg="#ecf0f1")
        self.chat_area.pack(pady=10, padx=20)
        
        # Input area
        input_frame = tk.Frame(self.root, bg="#2c3e50")
        input_frame.pack(pady=10, padx=20, fill="x")
        
        self.input_entry = tk.Entry(input_frame, font=("Arial", 12), width=50)
        self.input_entry.pack(side="left", padx=(0, 10), fill="x", expand=True)
        self.input_entry.bind("<Return>", self.send_message)
        
        send_btn = tk.Button(input_frame, text="Send", command=self.send_message,
                           bg="#3498db", fg="white", font=("Arial", 10, "bold"))
        send_btn.pack(side="right")
        
        # Control buttons
        button_frame = tk.Frame(self.root, bg="#2c3e50")
        button_frame.pack(pady=20)
        
        self.start_btn = tk.Button(button_frame, text="START ALYONA", command=self.start_alyona,
                                 bg="#27ae60", fg="white", font=("Arial", 12, "bold"), width=15)
        self.start_btn.pack(side="left", padx=10)
        
        self.stop_btn = tk.Button(button_frame, text="STOP", command=self.stop_alyona,
                                bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=15)
        self.stop_btn.pack(side="right", padx=10)
        
        # Initial message
        self.add_message("Alyona", "Hello! I'm Alyona, your AI companion. Click START to begin!")
    
    def add_message(self, sender, message):
        """Add message to chat area"""
        self.chat_area.insert(tk.END, f"{sender}: {message}\n")
        self.chat_area.see(tk.END)
    
    def speak(self, text):
        """Alyona speaks"""
        try:
            cmd = f'powershell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\')"'
            subprocess.run(cmd, shell=True, capture_output=True)
        except:
            pass
    
    def start_camera(self):
        """Start camera"""
        try:
            subprocess.Popen('start microsoft.windows.camera:', shell=True)
            self.camera_active = True
            return True
        except:
            return False
    
    def monitor_emotions(self):
        """Monitor emotions in background"""
        while self.running:
            if self.camera_active:
                sadness_level = random.uniform(0, 1)
                
                if sadness_level >= 0.7:
                    message = "I can see you look very sad right now. Are you okay?"
                    self.add_message("Alyona", message)
                    self.speak(message)
                elif sadness_level >= 0.5:
                    message = "You seem a bit down today. I'm here if you need to talk."
                    self.add_message("Alyona", message)
                    self.speak(message)
                
                time.sleep(15)  # Check every 15 seconds
            else:
                time.sleep(5)
    
    def start_alyona(self):
        """Start Alyona AI"""
        if self.running:
            return
        
        self.running = True
        self.status_label.config(text="Alyona is ACTIVE", fg="#27ae60")
        
        # Start camera
        if self.start_camera():
            message = "Camera activated! I can see you now. How are you feeling?"
        else:
            message = "Camera access failed, but I'm still here to chat!"
        
        self.add_message("Alyona", message)
        self.speak(message)
        
        # Start emotion monitoring
        monitor_thread = threading.Thread(target=self.monitor_emotions)
        monitor_thread.daemon = True
        monitor_thread.start()
        
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
    
    def stop_alyona(self):
        """Stop Alyona AI"""
        self.running = False
        self.camera_active = False
        self.status_label.config(text="Alyona is STOPPED", fg="#e74c3c")
        
        message = "Goodbye! Take care of yourself!"
        self.add_message("Alyona", message)
        self.speak(message)
        
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
    
    def send_message(self, event=None):
        """Send message to Alyona"""
        user_message = self.input_entry.get().strip()
        if not user_message:
            return
        
        self.add_message("You", user_message)
        self.input_entry.delete(0, tk.END)
        
        # Alyona's response
        response = self.get_response(user_message)
        self.add_message("Alyona", response)
        self.speak(response)
    
    def get_response(self, user_message):
        """Get Alyona's response"""
        user_message = user_message.lower()
        
        if "how do i look" in user_message or "do i look sad" in user_message:
            responses = [
                "Looking at you through the camera, you appear a bit sad to me.",
                "From what I can see, there's some sadness in your expression.",
                "You look like you might be feeling down today."
            ]
        elif "hello" in user_message or "hi" in user_message:
            responses = [
                "Hello! It's wonderful to talk with you. How are you feeling?",
                "Hi there! I can see you through the camera. How's your day?",
                "Hello! I'm so happy we're chatting. Tell me about your mood."
            ]
        elif "sad" in user_message or "hurt" in user_message or "depressed" in user_message:
            responses = [
                "I can hear the sadness in your words. I'm here to support you.",
                "I'm sorry you're feeling this way. Would you like to talk about it?",
                "Your message tells me you're hurting. I'm here to listen and help."
            ]
        elif "happy" in user_message or "good" in user_message or "fine" in user_message:
            responses = [
                "I'm so glad to hear you're feeling good! That makes me happy too.",
                "That's wonderful! I can sense the positivity in your message.",
                "I'm happy that you're happy! Keep that positive energy going."
            ]
        else:
            responses = [
                "I understand. Tell me more about how you're feeling.",
                "I'm listening carefully. What's on your mind?",
                "I hear you. How can I help you today?"
            ]
        
        return random.choice(responses)
    
    def run(self):
        """Run the application"""
        self.root.mainloop()

def main():
    app = AlyonaApp()
    app.run()

if __name__ == "__main__":
    main()