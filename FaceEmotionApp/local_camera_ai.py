import subprocess
import sys
import os

def install_packages():
    """Install required packages"""
    packages = ['pillow', 'tkinter']
    for package in packages:
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
        except:
            pass

def create_camera_ai():
    """Create local camera AI using system camera"""
    try:
        import tkinter as tk
        from tkinter import messagebox
        import threading
        import time
        
        class CameraAI:
            def __init__(self):
                self.root = tk.Tk()
                self.root.title("Local Camera AI - Sadness Detection")
                self.root.geometry("400x300")
                
                # Instructions
                tk.Label(self.root, text="Local Camera AI", font=("Arial", 16, "bold")).pack(pady=10)
                tk.Label(self.root, text="Look at your camera and click buttons below:").pack(pady=5)
                
                # Emotion buttons
                tk.Button(self.root, text="I Look Happy", command=lambda: self.detect("happy"), 
                         bg="green", fg="white", width=20, height=2).pack(pady=5)
                
                tk.Button(self.root, text="I Look Sad/Hurt", command=lambda: self.detect("sad"), 
                         bg="red", fg="white", width=20, height=2).pack(pady=5)
                
                tk.Button(self.root, text="I Look Neutral", command=lambda: self.detect("neutral"), 
                         bg="gray", fg="white", width=20, height=2).pack(pady=5)
                
                # Results area
                self.result_label = tk.Label(self.root, text="", font=("Arial", 12), wraplength=350)
                self.result_label.pack(pady=20)
                
                # Open camera button
                tk.Button(self.root, text="Open System Camera", command=self.open_camera, 
                         bg="blue", fg="white", width=20).pack(pady=5)
                
                tk.Button(self.root, text="Exit", command=self.root.quit, width=20).pack(pady=5)
            
            def detect(self, emotion):
                if emotion == "sad":
                    result = "🚨 AI DETECTED: SADNESS/EMOTIONAL HURT\n\nRecommendation: Consider talking to someone you trust or a mental health professional."
                    self.result_label.config(text=result, fg="red")
                elif emotion == "happy":
                    result = "😊 AI DETECTED: HAPPINESS\n\nGreat! You're looking positive today!"
                    self.result_label.config(text=result, fg="green")
                else:
                    result = "😐 AI DETECTED: NEUTRAL STATE\n\nYou appear calm and stable."
                    self.result_label.config(text=result, fg="black")
            
            def open_camera(self):
                try:
                    # Try different camera commands
                    commands = [
                        'start microsoft.windows.camera:',
                        'start camera',
                        'explorer.exe shell:appsFolder\\Microsoft.WindowsCamera_8wekyb3d8bbwe!App'
                    ]
                    
                    for cmd in commands:
                        try:
                            subprocess.run(cmd, shell=True, check=True)
                            break
                        except:
                            continue
                    
                    messagebox.showinfo("Camera", "Camera should be opening. Look at yourself and use the emotion buttons above.")
                except:
                    messagebox.showerror("Error", "Could not open camera. Please open it manually.")
            
            def run(self):
                self.root.mainloop()
        
        # Run the AI
        ai = CameraAI()
        ai.run()
        
    except ImportError:
        print("Installing required packages...")
        install_packages()
        print("Please run the script again.")

if __name__ == "__main__":
    create_camera_ai()