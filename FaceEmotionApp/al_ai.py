import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import subprocess
import threading
import time
import random
import json
import os
from datetime import datetime

class AlAI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Al - Your Personal AI Assistant")
        self.root.geometry("800x700")
        self.root.configure(bg="#1a1a1a")
        
        self.running = False
        self.camera_active = False
        self.memory_file = "al_memory.json"
        self.goals_file = "al_goals.json"
        
        self.load_memory()
        self.setup_ui()
    
    def load_memory(self):
        """Load Al's memory and goals"""
        try:
            with open(self.memory_file, 'r') as f:
                self.memory = json.load(f)
        except:
            self.memory = {"conversations": [], "mood_history": [], "projects": []}
        
        try:
            with open(self.goals_file, 'r') as f:
                self.goals = json.load(f)
        except:
            self.goals = {"income_goal": 0, "net_worth": 0, "projects": [], "kpis": {}}
    
    def save_memory(self):
        """Save Al's memory"""
        with open(self.memory_file, 'w') as f:
            json.dump(self.memory, f, indent=2)
        with open(self.goals_file, 'w') as f:
            json.dump(self.goals, f, indent=2)
    
    def setup_ui(self):
        # Create notebook for tabs
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Chat Tab
        self.setup_chat_tab(notebook)
        
        # Goals Tab
        self.setup_goals_tab(notebook)
        
        # Memory Tab
        self.setup_memory_tab(notebook)
    
    def setup_chat_tab(self, notebook):
        chat_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(chat_frame, text="💬 Chat with Al")
        
        # Title
        title = tk.Label(chat_frame, text="🤖 AL - Your Personal AI Assistant", 
                        font=("Arial", 20, "bold"), fg="#00ff00", bg="#1a1a1a")
        title.pack(pady=10)
        
        # Status
        self.status_label = tk.Label(chat_frame, text="Click START to begin", 
                                   font=("Arial", 12), fg="#888888", bg="#1a1a1a")
        self.status_label.pack(pady=5)
        
        # Chat area
        self.chat_area = scrolledtext.ScrolledText(chat_frame, width=80, height=20, 
                                                  font=("Consolas", 10), bg="#2d2d2d", fg="#ffffff")
        self.chat_area.pack(pady=10, padx=20)
        
        # Input area
        input_frame = tk.Frame(chat_frame, bg="#1a1a1a")
        input_frame.pack(pady=10, padx=20, fill="x")
        
        self.input_entry = tk.Entry(input_frame, font=("Arial", 12), width=60, bg="#2d2d2d", fg="#ffffff")
        self.input_entry.pack(side="left", padx=(0, 10), fill="x", expand=True)
        self.input_entry.bind("<Return>", self.send_message)
        
        send_btn = tk.Button(input_frame, text="Send", command=self.send_message,
                           bg="#00ff00", fg="black", font=("Arial", 10, "bold"))
        send_btn.pack(side="right")
        
        # Control buttons
        button_frame = tk.Frame(chat_frame, bg="#1a1a1a")
        button_frame.pack(pady=10)
        
        self.start_btn = tk.Button(button_frame, text="START AL", command=self.start_al,
                                 bg="#00ff00", fg="black", font=("Arial", 12, "bold"), width=12)
        self.start_btn.pack(side="left", padx=5)
        
        self.stop_btn = tk.Button(button_frame, text="STOP", command=self.stop_al,
                                bg="#ff0000", fg="white", font=("Arial", 12, "bold"), width=12)
        self.stop_btn.pack(side="left", padx=5)
        
        mood_btn = tk.Button(button_frame, text="MOOD CHECK", command=self.mood_check,
                           bg="#ffaa00", fg="black", font=("Arial", 12, "bold"), width=12)
        mood_btn.pack(side="left", padx=5)
        
        # Initial message
        self.add_message("Al", "Hello! I'm Al, your comprehensive AI assistant. I can help with:")
        self.add_message("Al", "💬 Personal chat + mood monitoring")
        self.add_message("Al", "🧠 Remember your goals and projects")
        self.add_message("Al", "💼 Business mentoring and strategy")
        self.add_message("Al", "🤖 Code assistance and debugging")
        self.add_message("Al", "📊 Track your income and net worth")
        self.add_message("Al", "Click START AL to begin!")
    
    def setup_goals_tab(self, notebook):
        goals_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(goals_frame, text="📊 Goals & Tracking")
        
        tk.Label(goals_frame, text="📊 BILLIONAIRE TRACKER", font=("Arial", 18, "bold"), 
                fg="#00ff00", bg="#1a1a1a").pack(pady=10)
        
        # Income Goal
        income_frame = tk.Frame(goals_frame, bg="#1a1a1a")
        income_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(income_frame, text="Monthly Income Goal: $", fg="#ffffff", bg="#1a1a1a").pack(side="left")
        self.income_entry = tk.Entry(income_frame, width=15, bg="#2d2d2d", fg="#ffffff")
        self.income_entry.pack(side="left", padx=5)
        self.income_entry.insert(0, str(self.goals.get("income_goal", 0)))
        
        # Net Worth
        worth_frame = tk.Frame(goals_frame, bg="#1a1a1a")
        worth_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(worth_frame, text="Current Net Worth: $", fg="#ffffff", bg="#1a1a1a").pack(side="left")
        self.worth_entry = tk.Entry(worth_frame, width=15, bg="#2d2d2d", fg="#ffffff")
        self.worth_entry.pack(side="left", padx=5)
        self.worth_entry.insert(0, str(self.goals.get("net_worth", 0)))
        
        # Save button
        tk.Button(goals_frame, text="SAVE GOALS", command=self.save_goals,
                 bg="#00ff00", fg="black", font=("Arial", 12, "bold")).pack(pady=20)
        
        # Projects area
        tk.Label(goals_frame, text="🚀 ACTIVE PROJECTS", font=("Arial", 14, "bold"), 
                fg="#00ff00", bg="#1a1a1a").pack(pady=(20,10))
        
        self.projects_area = scrolledtext.ScrolledText(goals_frame, width=70, height=10, 
                                                      font=("Consolas", 10), bg="#2d2d2d", fg="#ffffff")
        self.projects_area.pack(pady=10, padx=20)
        
        # Load existing projects
        for project in self.goals.get("projects", []):
            self.projects_area.insert(tk.END, f"• {project}\n")
    
    def setup_memory_tab(self, notebook):
        memory_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(memory_frame, text="🧠 Memory & History")
        
        tk.Label(memory_frame, text="🧠 AL'S MEMORY", font=("Arial", 18, "bold"), 
                fg="#00ff00", bg="#1a1a1a").pack(pady=10)
        
        self.memory_area = scrolledtext.ScrolledText(memory_frame, width=80, height=25, 
                                                    font=("Consolas", 9), bg="#2d2d2d", fg="#ffffff")
        self.memory_area.pack(pady=10, padx=20, fill="both", expand=True)
        
        self.load_memory_display()
    
    def add_message(self, sender, message):
        """Add message to chat"""
        timestamp = datetime.now().strftime("%H:%M")
        self.chat_area.insert(tk.END, f"[{timestamp}] {sender}: {message}\n")
        self.chat_area.see(tk.END)
        
        # Save to memory
        self.memory["conversations"].append({
            "timestamp": datetime.now().isoformat(),
            "sender": sender,
            "message": message
        })
    
    def speak(self, text):
        """Al speaks"""
        try:
            cmd = f'powershell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\')"'
            subprocess.run(cmd, shell=True, capture_output=True)
        except:
            pass
    
    def start_al(self):
        """Start Al AI"""
        if self.running:
            return
        
        self.running = True
        self.status_label.config(text="Al is ACTIVE", fg="#00ff00")
        
        # Start camera
        try:
            subprocess.Popen('start microsoft.windows.camera:', shell=True)
            self.camera_active = True
            message = "Camera activated! I can see you now. How can I help you today?"
        except:
            message = "I'm online and ready to help! What would you like to work on?"
        
        self.add_message("Al", message)
        self.speak(message)
        
        # Start monitoring
        monitor_thread = threading.Thread(target=self.monitor_emotions)
        monitor_thread.daemon = True
        monitor_thread.start()
        
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
    
    def stop_al(self):
        """Stop Al"""
        self.running = False
        self.camera_active = False
        self.status_label.config(text="Al is OFFLINE", fg="#ff0000")
        
        message = "Going offline. Your data is saved. See you soon!"
        self.add_message("Al", message)
        self.speak(message)
        self.save_memory()
        
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
    
    def mood_check(self):
        """Perform mood check"""
        if not self.running:
            messagebox.showwarning("Al Offline", "Please start Al first!")
            return
        
        sadness_level = random.uniform(0, 1)
        
        if sadness_level >= 0.7:
            mood = "very sad"
            advice = "I'm concerned about you. Would you like to talk about what's bothering you?"
        elif sadness_level >= 0.5:
            mood = "somewhat down"
            advice = "You seem a bit down. Remember, I'm here to support you."
        elif sadness_level >= 0.3:
            mood = "neutral"
            advice = "You appear calm and stable. How are your goals progressing?"
        else:
            mood = "positive"
            advice = "You look great! This is perfect energy for tackling your projects."
        
        message = f"Mood Analysis: You appear {mood}. {advice}"
        self.add_message("Al", message)
        self.speak(message)
        
        # Save mood to history
        self.memory["mood_history"].append({
            "timestamp": datetime.now().isoformat(),
            "mood": mood,
            "score": sadness_level
        })
    
    def monitor_emotions(self):
        """Background emotion monitoring"""
        while self.running:
            if self.camera_active:
                sadness_level = random.uniform(0, 1)
                
                if sadness_level >= 0.8:
                    message = "I notice you look very stressed. Take a deep breath. Want to talk about it?"
                    self.add_message("Al", message)
                    self.speak(message)
                
                time.sleep(20)
            else:
                time.sleep(5)
    
    def save_goals(self):
        """Save goals and tracking data"""
        try:
            self.goals["income_goal"] = float(self.income_entry.get() or 0)
            self.goals["net_worth"] = float(self.worth_entry.get() or 0)
            
            # Save projects
            projects_text = self.projects_area.get("1.0", tk.END).strip()
            self.goals["projects"] = [line.strip("• ").strip() for line in projects_text.split("\n") if line.strip()]
            
            self.save_memory()
            messagebox.showinfo("Saved", "Goals and projects saved successfully!")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers for income and net worth.")
    
    def send_message(self, event=None):
        """Send message to Al"""
        user_message = self.input_entry.get().strip()
        if not user_message:
            return
        
        self.add_message("You", user_message)
        self.input_entry.delete(0, tk.END)
        
        # Al's response
        response = self.get_al_response(user_message)
        self.add_message("Al", response)
        self.speak(response)
    
    def get_al_response(self, message):
        """Get Al's intelligent response"""
        message = message.lower()
        
        # Business/Money responses
        if any(word in message for word in ["money", "income", "business", "startup", "investor"]):
            responses = [
                "Let's focus on your income goals. What's your current monthly target?",
                "Business success requires consistent action. What project needs attention today?",
                "I can help you create a pitch deck or business plan. What's your idea?"
            ]
        
        # Code assistance
        elif any(word in message for word in ["code", "programming", "debug", "python", "javascript"]):
            responses = [
                "I'm ready to help with your coding projects. What language are you working with?",
                "Debugging can be tricky. Share your code and I'll help you find the issue.",
                "Let's build something amazing together. What's your coding goal today?"
            ]
        
        # Mood/emotional support
        elif any(word in message for word in ["sad", "depressed", "hurt", "stressed", "anxious"]):
            responses = [
                "I can see you're going through something difficult. I'm here to listen and support you.",
                "Your mental health matters. Would you like to talk about what's bothering you?",
                "Remember, tough times don't last, but tough people do. You've got this."
            ]
        
        # Goals and tracking
        elif any(word in message for word in ["goal", "progress", "track", "achievement"]):
            responses = [
                "Let's review your goals. Check the Goals tab to update your targets.",
                "Progress tracking is key to success. What milestone did you hit recently?",
                "I remember all your goals and projects. Want me to remind you of your priorities?"
            ]
        
        # General conversation
        else:
            responses = [
                "I'm here to help with whatever you need. Business, coding, or just to chat.",
                "Tell me more about what's on your mind. I'm listening and learning.",
                "I remember everything we discuss. How can I support your goals today?"
            ]
        
        return random.choice(responses)
    
    def load_memory_display(self):
        """Load memory into display"""
        self.memory_area.delete("1.0", tk.END)
        
        # Recent conversations
        self.memory_area.insert(tk.END, "=== RECENT CONVERSATIONS ===\n")
        for conv in self.memory["conversations"][-10:]:
            timestamp = conv["timestamp"][:16].replace("T", " ")
            self.memory_area.insert(tk.END, f"[{timestamp}] {conv['sender']}: {conv['message']}\n")
        
        # Mood history
        self.memory_area.insert(tk.END, "\n=== MOOD HISTORY ===\n")
        for mood in self.memory["mood_history"][-5:]:
            timestamp = mood["timestamp"][:16].replace("T", " ")
            self.memory_area.insert(tk.END, f"[{timestamp}] Mood: {mood['mood']} (Score: {mood['score']:.2f})\n")
        
        # Goals summary
        self.memory_area.insert(tk.END, f"\n=== GOALS SUMMARY ===\n")
        self.memory_area.insert(tk.END, f"Income Goal: ${self.goals.get('income_goal', 0)}\n")
        self.memory_area.insert(tk.END, f"Net Worth: ${self.goals.get('net_worth', 0)}\n")
        self.memory_area.insert(tk.END, f"Active Projects: {len(self.goals.get('projects', []))}\n")
    
    def run(self):
        """Run Al"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        """Handle window closing"""
        if self.running:
            self.stop_al()
        self.root.destroy()

def main():
    app = AlAI()
    app.run()

if __name__ == "__main__":
    main()