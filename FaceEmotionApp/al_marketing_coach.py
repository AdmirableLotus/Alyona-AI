import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import subprocess
import threading
import time
import random
import json
import os
from datetime import datetime, timedelta

class AlMarketingCoach:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Al - Your Marketing Coach & Business Assistant")
        self.root.geometry("900x800")
        self.root.configure(bg="#1a1a1a")
        
        self.running = False
        self.camera_active = False
        self.business_file = "al_business.json"
        
        self.load_business_data()
        self.setup_ui()
    
    def load_business_data(self):
        """Load business and marketing data"""
        try:
            with open(self.business_file, 'r') as f:
                self.business = json.load(f)
        except:
            self.business = {
                "product": "Coloring Book",
                "sales_goal": 50,
                "current_sales": 0,
                "tasks": [],
                "marketing_ideas": [],
                "completed_tasks": [],
                "reminders": []
            }
    
    def save_business_data(self):
        """Save business data"""
        with open(self.business_file, 'w') as f:
            json.dump(self.business, f, indent=2)
    
    def setup_ui(self):
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Marketing Coach Tab
        self.setup_marketing_tab(notebook)
        
        # Task Manager Tab
        self.setup_tasks_tab(notebook)
        
        # Sales Tracker Tab
        self.setup_sales_tab(notebook)
        
        # Chat Tab
        self.setup_chat_tab(notebook)
    
    def setup_marketing_tab(self, notebook):
        marketing_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(marketing_frame, text="🎨 Marketing Coach")
        
        tk.Label(marketing_frame, text="🎨 COLORING BOOK MARKETING COACH", 
                font=("Arial", 18, "bold"), fg="#ff6b6b", bg="#1a1a1a").pack(pady=10)
        
        # Quick Actions
        actions_frame = tk.Frame(marketing_frame, bg="#1a1a1a")
        actions_frame.pack(pady=20)
        
        tk.Button(actions_frame, text="📝 Generate Caption", command=self.generate_caption,
                 bg="#4ecdc4", fg="black", font=("Arial", 12, "bold"), width=18).pack(side="left", padx=5)
        
        tk.Button(actions_frame, text="💡 Marketing Ideas", command=self.marketing_ideas,
                 bg="#45b7d1", fg="white", font=("Arial", 12, "bold"), width=18).pack(side="left", padx=5)
        
        tk.Button(actions_frame, text="📊 Check Progress", command=self.check_progress,
                 bg="#96ceb4", fg="black", font=("Arial", 12, "bold"), width=18).pack(side="left", padx=5)
        
        # Marketing Output Area
        tk.Label(marketing_frame, text="📋 Marketing Content & Ideas:", 
                font=("Arial", 14, "bold"), fg="#ffffff", bg="#1a1a1a").pack(pady=(20,5))
        
        self.marketing_area = scrolledtext.ScrolledText(marketing_frame, width=90, height=15, 
                                                       font=("Arial", 11), bg="#2d2d2d", fg="#ffffff")
        self.marketing_area.pack(pady=10, padx=20)
        
        # Initial marketing tips
        self.marketing_area.insert(tk.END, "🎨 COLORING BOOK MARKETING TIPS:\n\n")
        self.marketing_area.insert(tk.END, "• Post relaxing, cozy content during evening hours\n")
        self.marketing_area.insert(tk.END, "• Use hashtags: #coloringbook #mindfulness #relaxation #adultcoloring\n")
        self.marketing_area.insert(tk.END, "• Share before/after coloring photos\n")
        self.marketing_area.insert(tk.END, "• Target stressed professionals and parents\n\n")
        self.marketing_area.insert(tk.END, "Click buttons above to get started!\n")
    
    def setup_tasks_tab(self, notebook):
        tasks_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(tasks_frame, text="✅ Task Manager")
        
        tk.Label(tasks_frame, text="✅ DAILY MARKETING TASKS", 
                font=("Arial", 18, "bold"), fg="#feca57", bg="#1a1a1a").pack(pady=10)
        
        # Add Task
        add_frame = tk.Frame(tasks_frame, bg="#1a1a1a")
        add_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(add_frame, text="New Task:", fg="#ffffff", bg="#1a1a1a").pack(side="left")
        self.task_entry = tk.Entry(add_frame, width=50, bg="#2d2d2d", fg="#ffffff")
        self.task_entry.pack(side="left", padx=10, fill="x", expand=True)
        
        tk.Button(add_frame, text="Add Task", command=self.add_task,
                 bg="#feca57", fg="black", font=("Arial", 10, "bold")).pack(side="right")
        
        # Tasks List
        self.tasks_area = scrolledtext.ScrolledText(tasks_frame, width=90, height=20, 
                                                   font=("Arial", 11), bg="#2d2d2d", fg="#ffffff")
        self.tasks_area.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Complete Task Button
        tk.Button(tasks_frame, text="✅ Mark Task Complete", command=self.complete_task,
                 bg="#2ed573", fg="black", font=("Arial", 12, "bold")).pack(pady=10)
        
        self.load_tasks()
    
    def setup_sales_tab(self, notebook):
        sales_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(sales_frame, text="📊 Sales Tracker")
        
        tk.Label(sales_frame, text="📊 COLORING BOOK SALES TRACKER", 
                font=("Arial", 18, "bold"), fg="#a55eea", bg="#1a1a1a").pack(pady=10)
        
        # Sales Goal
        goal_frame = tk.Frame(sales_frame, bg="#1a1a1a")
        goal_frame.pack(pady=20, padx=20, fill="x")
        
        tk.Label(goal_frame, text="Monthly Sales Goal:", fg="#ffffff", bg="#1a1a1a").pack(side="left")
        self.goal_entry = tk.Entry(goal_frame, width=10, bg="#2d2d2d", fg="#ffffff")
        self.goal_entry.pack(side="left", padx=10)
        self.goal_entry.insert(0, str(self.business["sales_goal"]))
        
        tk.Label(goal_frame, text="Current Sales:", fg="#ffffff", bg="#1a1a1a").pack(side="left", padx=(20,0))
        self.sales_entry = tk.Entry(goal_frame, width=10, bg="#2d2d2d", fg="#ffffff")
        self.sales_entry.pack(side="left", padx=10)
        self.sales_entry.insert(0, str(self.business["current_sales"]))
        
        tk.Button(goal_frame, text="Update", command=self.update_sales,
                 bg="#a55eea", fg="white", font=("Arial", 10, "bold")).pack(side="left", padx=10)
        
        # Progress Display
        self.progress_label = tk.Label(sales_frame, text="", font=("Arial", 14, "bold"), 
                                      fg="#ffffff", bg="#1a1a1a")
        self.progress_label.pack(pady=20)
        
        # Sales Analytics
        self.sales_area = scrolledtext.ScrolledText(sales_frame, width=90, height=15, 
                                                   font=("Arial", 11), bg="#2d2d2d", fg="#ffffff")
        self.sales_area.pack(pady=10, padx=20)
        
        self.update_progress_display()
    
    def setup_chat_tab(self, notebook):
        chat_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(chat_frame, text="💬 Chat with Al")
        
        tk.Label(chat_frame, text="💬 CHAT WITH AL - YOUR MARKETING COACH", 
                font=("Arial", 16, "bold"), fg="#00ff00", bg="#1a1a1a").pack(pady=10)
        
        # Status
        self.status_label = tk.Label(chat_frame, text="Click START to begin coaching", 
                                   font=("Arial", 12), fg="#888888", bg="#1a1a1a")
        self.status_label.pack(pady=5)
        
        # Chat area
        self.chat_area = scrolledtext.ScrolledText(chat_frame, width=80, height=18, 
                                                  font=("Arial", 10), bg="#2d2d2d", fg="#ffffff")
        self.chat_area.pack(pady=10, padx=20)
        
        # Input
        input_frame = tk.Frame(chat_frame, bg="#1a1a1a")
        input_frame.pack(pady=10, padx=20, fill="x")
        
        self.chat_entry = tk.Entry(input_frame, font=("Arial", 12), bg="#2d2d2d", fg="#ffffff")
        self.chat_entry.pack(side="left", fill="x", expand=True, padx=(0,10))
        self.chat_entry.bind("<Return>", self.send_chat)
        
        tk.Button(input_frame, text="Send", command=self.send_chat,
                 bg="#00ff00", fg="black", font=("Arial", 10, "bold")).pack(side="right")
        
        # Control buttons
        button_frame = tk.Frame(chat_frame, bg="#1a1a1a")
        button_frame.pack(pady=10)
        
        self.start_btn = tk.Button(button_frame, text="START AL", command=self.start_al,
                                 bg="#00ff00", fg="black", font=("Arial", 12, "bold"), width=12)
        self.start_btn.pack(side="left", padx=5)
        
        self.stop_btn = tk.Button(button_frame, text="STOP", command=self.stop_al,
                                bg="#ff0000", fg="white", font=("Arial", 12, "bold"), width=12)
        self.stop_btn.pack(side="left", padx=5)
        
        # Initial message
        self.add_chat_message("Al", "Hello! I'm Al, your marketing coach. I'll help you sell your coloring book!")
        self.add_chat_message("Al", "I can help with: captions, tasks, sales tracking, and motivation!")
    
    def generate_caption(self):
        """Generate social media captions"""
        captions = [
            "🌸 Unwind after a long day with peaceful coloring. Your mind deserves this break! Available on Etsy now. #coloringbook #mindfulness #relaxation",
            
            "🍂 Fall vibes and cozy coloring sessions go perfectly together. Grab your copy today! #adultcoloring #fallvibes #selfcare",
            
            "✨ Transform stress into beautiful art, one page at a time. Your coloring book is waiting! #stressrelief #coloringtherapy #mindfulart",
            
            "🌙 Evening ritual: hot tea, soft music, and your favorite coloring book. Pure bliss! #eveningritual #coloringbook #peaceful",
            
            "💝 Perfect gift for anyone who needs more calm in their life. Coloring books make hearts happy! #giftidea #coloringbook #happiness"
        ]
        
        caption = random.choice(captions)
        self.marketing_area.insert(tk.END, f"\n📝 GENERATED CAPTION:\n{caption}\n\n")
        self.marketing_area.see(tk.END)
        
        self.speak("Here's a fresh caption for your coloring book marketing!")
    
    def marketing_ideas(self):
        """Generate marketing ideas"""
        ideas = [
            "📸 Post a time-lapse video of someone coloring a page",
            "🎁 Create a bundle offer: coloring book + colored pencils",
            "👥 Partner with stress-relief or wellness Instagram accounts",
            "📝 Write a blog post about the benefits of adult coloring",
            "🏷️ Run a limited-time discount for new followers",
            "📱 Create Instagram Stories showing different pages",
            "💌 Email your customers asking for reviews",
            "🎨 Host a virtual coloring session on social media",
            "📊 Survey customers about their favorite pages",
            "🌟 Feature customer coloring photos on your page"
        ]
        
        selected_ideas = random.sample(ideas, 3)
        
        self.marketing_area.insert(tk.END, f"\n💡 MARKETING IDEAS FOR TODAY:\n")
        for idea in selected_ideas:
            self.marketing_area.insert(tk.END, f"{idea}\n")
        self.marketing_area.insert(tk.END, "\n")
        self.marketing_area.see(tk.END)
        
        self.speak("I've generated some fresh marketing ideas for your coloring book!")
    
    def check_progress(self):
        """Check marketing progress"""
        goal = self.business["sales_goal"]
        current = self.business["current_sales"]
        percentage = (current / goal * 100) if goal > 0 else 0
        remaining = goal - current
        
        progress_text = f"""
📊 PROGRESS REPORT:
Sales Goal: {goal} books
Current Sales: {current} books
Progress: {percentage:.1f}%
Remaining: {remaining} books to reach goal

✅ Completed Tasks: {len(self.business['completed_tasks'])}
📋 Pending Tasks: {len(self.business['tasks'])}
"""
        
        self.marketing_area.insert(tk.END, progress_text + "\n")
        self.marketing_area.see(tk.END)
        
        if percentage >= 100:
            self.speak("Congratulations! You've reached your sales goal!")
        elif percentage >= 75:
            self.speak("Great progress! You're almost at your goal!")
        else:
            self.speak("Keep pushing! Every sale gets you closer to your goal!")
    
    def add_task(self):
        """Add new marketing task"""
        task = self.task_entry.get().strip()
        if task:
            self.business["tasks"].append({
                "task": task,
                "created": datetime.now().isoformat(),
                "completed": False
            })
            self.task_entry.delete(0, tk.END)
            self.save_business_data()
            self.load_tasks()
            self.speak("Task added! Stay focused on your goals!")
    
    def load_tasks(self):
        """Load tasks into display"""
        self.tasks_area.delete("1.0", tk.END)
        
        self.tasks_area.insert(tk.END, "📋 PENDING MARKETING TASKS:\n\n")
        for i, task in enumerate(self.business["tasks"]):
            self.tasks_area.insert(tk.END, f"{i+1}. {task['task']}\n")
        
        self.tasks_area.insert(tk.END, f"\n✅ COMPLETED TASKS ({len(self.business['completed_tasks'])}):\n\n")
        for task in self.business["completed_tasks"][-5:]:  # Show last 5
            self.tasks_area.insert(tk.END, f"✓ {task['task']}\n")
    
    def complete_task(self):
        """Mark first task as complete"""
        if self.business["tasks"]:
            completed_task = self.business["tasks"].pop(0)
            completed_task["completed"] = True
            completed_task["completed_date"] = datetime.now().isoformat()
            self.business["completed_tasks"].append(completed_task)
            self.save_business_data()
            self.load_tasks()
            self.speak("Great job! Task completed. You're making progress!")
    
    def update_sales(self):
        """Update sales data"""
        try:
            self.business["sales_goal"] = int(self.goal_entry.get())
            self.business["current_sales"] = int(self.sales_entry.get())
            self.save_business_data()
            self.update_progress_display()
            messagebox.showinfo("Updated", "Sales data updated successfully!")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
    
    def update_progress_display(self):
        """Update progress display"""
        goal = self.business["sales_goal"]
        current = self.business["current_sales"]
        percentage = (current / goal * 100) if goal > 0 else 0
        
        self.progress_label.config(text=f"Progress: {current}/{goal} books ({percentage:.1f}%)")
        
        # Update sales area
        self.sales_area.delete("1.0", tk.END)
        self.sales_area.insert(tk.END, f"📊 SALES ANALYTICS:\n\n")
        self.sales_area.insert(tk.END, f"Monthly Goal: {goal} books\n")
        self.sales_area.insert(tk.END, f"Current Sales: {current} books\n")
        self.sales_area.insert(tk.END, f"Progress: {percentage:.1f}%\n")
        self.sales_area.insert(tk.END, f"Remaining: {goal - current} books\n\n")
        
        if percentage >= 100:
            self.sales_area.insert(tk.END, "🎉 GOAL ACHIEVED! Congratulations!\n")
        elif percentage >= 75:
            self.sales_area.insert(tk.END, "🔥 So close! Push for the finish line!\n")
        elif percentage >= 50:
            self.sales_area.insert(tk.END, "💪 Halfway there! Keep the momentum!\n")
        else:
            self.sales_area.insert(tk.END, "🚀 Just getting started! You've got this!\n")
    
    def start_al(self):
        """Start Al coaching"""
        if self.running:
            return
        
        self.running = True
        self.status_label.config(text="Al is COACHING you!", fg="#00ff00")
        
        # Start camera
        try:
            subprocess.Popen('start microsoft.windows.camera:', shell=True)
            self.camera_active = True
        except:
            pass
        
        message = "I'm here to coach you to success! Let's sell some coloring books!"
        self.add_chat_message("Al", message)
        self.speak(message)
        
        # Start coaching reminders
        coaching_thread = threading.Thread(target=self.coaching_loop)
        coaching_thread.daemon = True
        coaching_thread.start()
        
        self.start_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
    
    def stop_al(self):
        """Stop Al"""
        self.running = False
        self.camera_active = False
        self.status_label.config(text="Al is OFFLINE", fg="#ff0000")
        
        message = "Keep working on your goals! I'll be here when you need motivation!"
        self.add_chat_message("Al", message)
        self.speak(message)
        self.save_business_data()
        
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
    
    def coaching_loop(self):
        """Background coaching and reminders"""
        while self.running:
            # Check for pending tasks
            if len(self.business["tasks"]) > 0:
                if random.random() < 0.3:  # 30% chance every loop
                    task = self.business["tasks"][0]["task"]
                    message = f"Reminder: Don't forget to {task}!"
                    self.add_chat_message("Al", message)
                    self.speak("You have pending marketing tasks. Stay focused!")
            
            # Motivational check
            if random.random() < 0.2:  # 20% chance
                motivational_messages = [
                    "Every successful business started with someone taking action!",
                    "Your coloring book can bring joy to so many people!",
                    "Consistency in marketing leads to sales success!",
                    "You're building something amazing. Keep going!"
                ]
                message = random.choice(motivational_messages)
                self.add_chat_message("Al", message)
            
            time.sleep(30)  # Check every 30 seconds
    
    def add_chat_message(self, sender, message):
        """Add message to chat"""
        timestamp = datetime.now().strftime("%H:%M")
        self.chat_area.insert(tk.END, f"[{timestamp}] {sender}: {message}\n")
        self.chat_area.see(tk.END)
    
    def send_chat(self, event=None):
        """Send chat message"""
        message = self.chat_entry.get().strip()
        if not message:
            return
        
        self.add_chat_message("You", message)
        self.chat_entry.delete(0, tk.END)
        
        # Al's response
        response = self.get_coaching_response(message)
        self.add_chat_message("Al", response)
        self.speak(response)
    
    def get_coaching_response(self, message):
        """Get Al's coaching response"""
        message = message.lower()
        
        if any(word in message for word in ["help", "stuck", "don't know"]):
            return "I'm here to help! Try generating a caption or checking your marketing ideas tab."
        
        elif any(word in message for word in ["sales", "money", "income"]):
            current = self.business["current_sales"]
            goal = self.business["sales_goal"]
            return f"You've sold {current} out of {goal} books. Every post and task gets you closer!"
        
        elif any(word in message for word in ["tired", "overwhelmed", "stressed"]):
            return "I understand marketing can be overwhelming. Take it one task at a time. You're doing great!"
        
        elif any(word in message for word in ["motivation", "encourage"]):
            return "Your coloring book brings peace to people's lives. That's a beautiful mission worth pursuing!"
        
        else:
            return "I'm here to support your coloring book business. What marketing task should we tackle today?"
    
    def speak(self, text):
        """Al speaks"""
        try:
            cmd = f'powershell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\')"'
            subprocess.run(cmd, shell=True, capture_output=True)
        except:
            pass
    
    def run(self):
        """Run the application"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()
    
    def on_closing(self):
        """Handle closing"""
        if self.running:
            self.stop_al()
        self.root.destroy()

def main():
    app = AlMarketingCoach()
    app.run()

if __name__ == "__main__":
    main()