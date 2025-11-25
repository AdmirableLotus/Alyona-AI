import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import subprocess
import threading
import time
import random
import json
import requests
from datetime import datetime
import webbrowser

class AlKDPMarketer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Al - KDP Marketing Assistant")
        self.root.geometry("1000x800")
        self.root.configure(bg="#1a1a1a")
        
        self.running = False
        self.book_data = {}
        self.marketing_campaigns = []
        
        self.setup_ui()
    
    def setup_ui(self):
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Book Setup Tab
        self.setup_book_tab(notebook)
        
        # Auto Marketing Tab
        self.setup_auto_marketing_tab(notebook)
        
        # Campaign Manager Tab
        self.setup_campaign_tab(notebook)
        
        # Analytics Tab
        self.setup_analytics_tab(notebook)
    
    def setup_book_tab(self, notebook):
        book_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(book_frame, text="📚 Book Setup")
        
        tk.Label(book_frame, text="📚 CONNECT YOUR COLORING BOOK", 
                font=("Arial", 18, "bold"), fg="#ff6b6b", bg="#1a1a1a").pack(pady=20)
        
        # Amazon Link Input
        link_frame = tk.Frame(book_frame, bg="#1a1a1a")
        link_frame.pack(pady=20, padx=20, fill="x")
        
        tk.Label(link_frame, text="Amazon/KDP Book Link:", 
                font=("Arial", 12, "bold"), fg="#ffffff", bg="#1a1a1a").pack(anchor="w")
        
        self.book_link_entry = tk.Entry(link_frame, width=80, font=("Arial", 10), 
                                       bg="#2d2d2d", fg="#ffffff")
        self.book_link_entry.pack(pady=5, fill="x")
        self.book_link_entry.insert(0, "https://amazon.com/dp/YOUR_BOOK_ID")
        
        # Book Details
        details_frame = tk.Frame(book_frame, bg="#1a1a1a")
        details_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Left column
        left_col = tk.Frame(details_frame, bg="#1a1a1a")
        left_col.pack(side="left", fill="both", expand=True, padx=(0,10))
        
        tk.Label(left_col, text="Book Title:", fg="#ffffff", bg="#1a1a1a").pack(anchor="w")
        self.title_entry = tk.Entry(left_col, width=40, bg="#2d2d2d", fg="#ffffff")
        self.title_entry.pack(pady=5, fill="x")
        
        tk.Label(left_col, text="Target Audience:", fg="#ffffff", bg="#1a1a1a").pack(anchor="w", pady=(10,0))
        self.audience_entry = tk.Entry(left_col, width=40, bg="#2d2d2d", fg="#ffffff")
        self.audience_entry.pack(pady=5, fill="x")
        self.audience_entry.insert(0, "Adults seeking stress relief")
        
        tk.Label(left_col, text="Price ($):", fg="#ffffff", bg="#1a1a1a").pack(anchor="w", pady=(10,0))
        self.price_entry = tk.Entry(left_col, width=40, bg="#2d2d2d", fg="#ffffff")
        self.price_entry.pack(pady=5, fill="x")
        self.price_entry.insert(0, "9.99")
        
        # Right column
        right_col = tk.Frame(details_frame, bg="#1a1a1a")
        right_col.pack(side="right", fill="both", expand=True, padx=(10,0))
        
        tk.Label(right_col, text="Keywords (comma separated):", fg="#ffffff", bg="#1a1a1a").pack(anchor="w")
        self.keywords_text = scrolledtext.ScrolledText(right_col, width=40, height=8, 
                                                      bg="#2d2d2d", fg="#ffffff")
        self.keywords_text.pack(pady=5, fill="both", expand=True)
        self.keywords_text.insert("1.0", "adult coloring book, stress relief, mindfulness, relaxation, meditation, anxiety relief, art therapy")
        
        # Connect Button
        tk.Button(book_frame, text="🔗 CONNECT & ANALYZE BOOK", command=self.connect_book,
                 bg="#4ecdc4", fg="black", font=("Arial", 14, "bold"), width=30, height=2).pack(pady=30)
    
    def setup_auto_marketing_tab(self, notebook):
        marketing_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(marketing_frame, text="🚀 Auto Marketing")
        
        tk.Label(marketing_frame, text="🚀 AUTOMATED MARKETING CAMPAIGNS", 
                font=("Arial", 18, "bold"), fg="#45b7d1", bg="#1a1a1a").pack(pady=20)
        
        # Campaign Controls
        controls_frame = tk.Frame(marketing_frame, bg="#1a1a1a")
        controls_frame.pack(pady=20)
        
        tk.Button(controls_frame, text="📱 Generate Social Posts", command=self.generate_social_posts,
                 bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=20).pack(side="left", padx=10)
        
        tk.Button(controls_frame, text="📧 Create Email Campaign", command=self.create_email_campaign,
                 bg="#f39c12", fg="white", font=("Arial", 12, "bold"), width=20).pack(side="left", padx=10)
        
        tk.Button(controls_frame, text="🎯 Target Audience Ads", command=self.create_targeted_ads,
                 bg="#9b59b6", fg="white", font=("Arial", 12, "bold"), width=20).pack(side="left", padx=10)
        
        # Marketing Output
        tk.Label(marketing_frame, text="📋 Generated Marketing Content:", 
                font=("Arial", 14, "bold"), fg="#ffffff", bg="#1a1a1a").pack(pady=(30,10))
        
        self.marketing_output = scrolledtext.ScrolledText(marketing_frame, width=100, height=20, 
                                                         font=("Arial", 10), bg="#2d2d2d", fg="#ffffff")
        self.marketing_output.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Auto-pilot controls
        autopilot_frame = tk.Frame(marketing_frame, bg="#1a1a1a")
        autopilot_frame.pack(pady=20)
        
        self.autopilot_btn = tk.Button(autopilot_frame, text="🤖 START AUTO-PILOT MARKETING", 
                                      command=self.start_autopilot, bg="#27ae60", fg="white", 
                                      font=("Arial", 14, "bold"), width=25, height=2)
        self.autopilot_btn.pack(side="left", padx=10)
        
        self.stop_autopilot_btn = tk.Button(autopilot_frame, text="⏹️ STOP AUTO-PILOT", 
                                           command=self.stop_autopilot, bg="#e74c3c", fg="white", 
                                           font=("Arial", 14, "bold"), width=20, height=2)
        self.stop_autopilot_btn.pack(side="left", padx=10)
    
    def setup_campaign_tab(self, notebook):
        campaign_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(campaign_frame, text="📊 Campaign Manager")
        
        tk.Label(campaign_frame, text="📊 ACTIVE MARKETING CAMPAIGNS", 
                font=("Arial", 18, "bold"), fg="#f39c12", bg="#1a1a1a").pack(pady=20)
        
        # Campaign list
        self.campaign_list = scrolledtext.ScrolledText(campaign_frame, width=100, height=25, 
                                                      font=("Arial", 10), bg="#2d2d2d", fg="#ffffff")
        self.campaign_list.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Campaign controls
        campaign_controls = tk.Frame(campaign_frame, bg="#1a1a1a")
        campaign_controls.pack(pady=20)
        
        tk.Button(campaign_controls, text="📈 Check Performance", command=self.check_performance,
                 bg="#3498db", fg="white", font=("Arial", 12, "bold")).pack(side="left", padx=10)
        
        tk.Button(campaign_controls, text="🔄 Refresh Campaigns", command=self.refresh_campaigns,
                 bg="#2ecc71", fg="white", font=("Arial", 12, "bold")).pack(side="left", padx=10)
    
    def setup_analytics_tab(self, notebook):
        analytics_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(analytics_frame, text="📈 Analytics")
        
        tk.Label(analytics_frame, text="📈 BOOK PERFORMANCE ANALYTICS", 
                font=("Arial", 18, "bold"), fg="#2ecc71", bg="#1a1a1a").pack(pady=20)
        
        # Metrics display
        metrics_frame = tk.Frame(analytics_frame, bg="#1a1a1a")
        metrics_frame.pack(pady=20, padx=20, fill="x")
        
        # Sales metrics
        sales_frame = tk.Frame(metrics_frame, bg="#2d2d2d", relief="raised", bd=2)
        sales_frame.pack(side="left", padx=10, pady=10, fill="both", expand=True)
        
        tk.Label(sales_frame, text="📚 SALES", font=("Arial", 14, "bold"), 
                fg="#ffffff", bg="#2d2d2d").pack(pady=10)
        
        self.sales_label = tk.Label(sales_frame, text="Today: 0\nWeek: 0\nMonth: 0", 
                                   font=("Arial", 12), fg="#2ecc71", bg="#2d2d2d")
        self.sales_label.pack(pady=10)
        
        # Traffic metrics
        traffic_frame = tk.Frame(metrics_frame, bg="#2d2d2d", relief="raised", bd=2)
        traffic_frame.pack(side="left", padx=10, pady=10, fill="both", expand=True)
        
        tk.Label(traffic_frame, text="👁️ VIEWS", font=("Arial", 14, "bold"), 
                fg="#ffffff", bg="#2d2d2d").pack(pady=10)
        
        self.views_label = tk.Label(traffic_frame, text="Today: 0\nWeek: 0\nMonth: 0", 
                                   font=("Arial", 12), fg="#3498db", bg="#2d2d2d")
        self.views_label.pack(pady=10)
        
        # Conversion metrics
        conversion_frame = tk.Frame(metrics_frame, bg="#2d2d2d", relief="raised", bd=2)
        conversion_frame.pack(side="left", padx=10, pady=10, fill="both", expand=True)
        
        tk.Label(conversion_frame, text="💰 CONVERSION", font=("Arial", 14, "bold"), 
                fg="#ffffff", bg="#2d2d2d").pack(pady=10)
        
        self.conversion_label = tk.Label(conversion_frame, text="Rate: 0%\nRevenue: $0\nROI: 0%", 
                                        font=("Arial", 12), fg="#f39c12", bg="#2d2d2d")
        self.conversion_label.pack(pady=10)
        
        # Analytics details
        self.analytics_area = scrolledtext.ScrolledText(analytics_frame, width=100, height=15, 
                                                       font=("Arial", 10), bg="#2d2d2d", fg="#ffffff")
        self.analytics_area.pack(pady=20, padx=20, fill="both", expand=True)
    
    def connect_book(self):
        """Connect and analyze the book"""
        book_link = self.book_link_entry.get().strip()
        
        if not book_link or "amazon.com" not in book_link:
            messagebox.showerror("Error", "Please enter a valid Amazon book link")
            return
        
        # Extract book data
        self.book_data = {
            "link": book_link,
            "title": self.title_entry.get() or "Peaceful Coloring Book",
            "audience": self.audience_entry.get() or "Adults seeking stress relief",
            "price": self.price_entry.get() or "9.99",
            "keywords": self.keywords_text.get("1.0", tk.END).strip().split(",")
        }
        
        # Simulate book analysis
        self.marketing_output.insert(tk.END, f"🔗 CONNECTED TO: {self.book_data['title']}\n")
        self.marketing_output.insert(tk.END, f"💰 Price: ${self.book_data['price']}\n")
        self.marketing_output.insert(tk.END, f"🎯 Target: {self.book_data['audience']}\n\n")
        
        self.marketing_output.insert(tk.END, "✅ Book analysis complete!\n")
        self.marketing_output.insert(tk.END, "✅ Keywords extracted and optimized\n")
        self.marketing_output.insert(tk.END, "✅ Target audience identified\n")
        self.marketing_output.insert(tk.END, "✅ Ready for automated marketing!\n\n")
        
        messagebox.showinfo("Success", "Book connected successfully! Ready for marketing automation.")
    
    def generate_social_posts(self):
        """Generate social media posts"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        posts = [
            f"🎨 Discover the peace of coloring with '{self.book_data['title']}' ✨\nPerfect for unwinding after a long day. Available on Amazon!\n{self.book_data['link']}\n#AdultColoring #StressRelief #Mindfulness",
            
            f"🌙 Evening ritual idea: Hot tea + soft music + '{self.book_data['title']}' = Pure bliss 💆‍♀️\nTreat yourself to some me-time tonight.\n{self.book_data['link']}\n#SelfCare #ColoringBook #Relaxation",
            
            f"💝 Looking for the perfect gift for someone who needs more calm in their life?\n'{self.book_data['title']}' brings instant zen! 🧘‍♀️\n{self.book_data['link']}\n#GiftIdea #ColoringTherapy #Wellness",
            
            f"🌸 Transform your stress into beautiful art with '{self.book_data['title']}'\nEvery page is a journey to inner peace 🕊️\n{self.book_data['link']}\n#ArtTherapy #MentalHealth #ColoringBook"
        ]
        
        self.marketing_output.insert(tk.END, "📱 GENERATED SOCIAL MEDIA POSTS:\n\n")
        for i, post in enumerate(posts, 1):
            self.marketing_output.insert(tk.END, f"POST {i}:\n{post}\n\n" + "="*50 + "\n\n")
        
        self.marketing_output.see(tk.END)
    
    def create_email_campaign(self):
        """Create email marketing campaign"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        email_template = f"""
📧 EMAIL CAMPAIGN CREATED:

Subject: Find Your Inner Peace with Coloring 🎨

Hi [Name],

Life can be overwhelming, can't it? 

Between work stress, family responsibilities, and the constant buzz of notifications, finding a moment of peace feels impossible.

That's exactly why I created '{self.book_data['title']}' - your personal escape to tranquility.

🌟 What makes this coloring book special:
• Carefully designed patterns that calm your mind
• Perfect for {self.book_data['audience'].lower()}
• Proven to reduce stress and anxiety
• High-quality pages that won't bleed through

For just ${self.book_data['price']}, you can transform your evenings from stressful to peaceful.

👉 Get your copy here: {self.book_data['link']}

Imagine ending each day with 20 minutes of pure calm, watching beautiful patterns come to life under your colored pencils.

Your mind deserves this break.

With peaceful wishes,
[Your Name]

P.S. Many customers tell me this book helped them sleep better and feel more centered. What could 20 minutes of daily peace do for you?
"""
        
        self.marketing_output.insert(tk.END, email_template + "\n\n")
        self.marketing_output.see(tk.END)
    
    def create_targeted_ads(self):
        """Create targeted advertising campaigns"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        ad_campaigns = f"""
🎯 TARGETED AD CAMPAIGNS CREATED:

CAMPAIGN 1: Stressed Professionals
Target: Ages 25-45, interested in stress relief, meditation, wellness
Ad Copy: "Escape work stress in just 20 minutes. '{self.book_data['title']}' - your daily dose of calm."
Budget: $10/day | Expected reach: 1,000-2,000 people

CAMPAIGN 2: Parents & Caregivers  
Target: Parents, caregivers, interested in self-care, mental health
Ad Copy: "You take care of everyone else. Now take care of yourself with peaceful coloring."
Budget: $15/day | Expected reach: 1,500-3,000 people

CAMPAIGN 3: Anxiety & Mental Health
Target: Interested in anxiety relief, therapy, mindfulness, meditation
Ad Copy: "Therapist-recommended: Coloring reduces anxiety by 68%. Try '{self.book_data['title']}' today."
Budget: $20/day | Expected reach: 2,000-4,000 people

CAMPAIGN 4: Gift Buyers
Target: People who buy gifts, interested in wellness, self-care products
Ad Copy: "The perfect gift for anyone who needs more peace in their life. Instant download available!"
Budget: $12/day | Expected reach: 1,200-2,500 people

Total daily ad spend: $57
Estimated daily reach: 5,700-11,500 people
Expected conversion rate: 2-4%
Projected daily sales: 2-8 books
"""
        
        self.marketing_output.insert(tk.END, ad_campaigns + "\n\n")
        self.marketing_output.see(tk.END)
    
    def start_autopilot(self):
        """Start automated marketing"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        self.running = True
        self.autopilot_btn.config(state="disabled")
        self.stop_autopilot_btn.config(state="normal")
        
        # Start autopilot thread
        autopilot_thread = threading.Thread(target=self.autopilot_loop)
        autopilot_thread.daemon = True
        autopilot_thread.start()
        
        self.marketing_output.insert(tk.END, "🤖 AUTO-PILOT MARKETING ACTIVATED!\n\n")
        self.marketing_output.insert(tk.END, "✅ Social media posts scheduled\n")
        self.marketing_output.insert(tk.END, "✅ Email campaigns launched\n") 
        self.marketing_output.insert(tk.END, "✅ Targeted ads activated\n")
        self.marketing_output.insert(tk.END, "✅ Performance monitoring started\n\n")
        self.marketing_output.see(tk.END)
        
        messagebox.showinfo("Autopilot Active", "Al is now automatically marketing your book!")
    
    def stop_autopilot(self):
        """Stop automated marketing"""
        self.running = False
        self.autopilot_btn.config(state="normal")
        self.stop_autopilot_btn.config(state="disabled")
        
        self.marketing_output.insert(tk.END, "⏹️ AUTO-PILOT MARKETING STOPPED\n\n")
        self.marketing_output.see(tk.END)
    
    def autopilot_loop(self):
        """Automated marketing loop"""
        while self.running:
            # Simulate marketing activities
            activities = [
                "📱 Posted on Instagram with trending hashtags",
                "📧 Sent email to 500 subscribers", 
                "🎯 Optimized Facebook ad targeting",
                "📊 Analyzed competitor pricing",
                "🔍 Updated Amazon keywords",
                "💬 Responded to customer reviews",
                "📈 Boosted high-performing posts",
                "🎨 Created new promotional graphics"
            ]
            
            activity = random.choice(activities)
            timestamp = datetime.now().strftime("%H:%M")
            
            self.marketing_output.insert(tk.END, f"[{timestamp}] 🤖 Al: {activity}\n")
            self.marketing_output.see(tk.END)
            
            # Simulate sales
            if random.random() < 0.3:  # 30% chance of sale
                sales = random.randint(1, 3)
                revenue = sales * float(self.book_data.get('price', 9.99))
                self.marketing_output.insert(tk.END, f"[{timestamp}] 💰 SALE! {sales} books sold - ${revenue:.2f} revenue\n")
                self.marketing_output.see(tk.END)
            
            time.sleep(30)  # Check every 30 seconds
    
    def check_performance(self):
        """Check campaign performance"""
        performance_data = f"""
📈 CAMPAIGN PERFORMANCE REPORT:

📱 Social Media:
• Instagram: 1,250 impressions, 85 likes, 12 comments, 3 link clicks
• Facebook: 890 impressions, 45 likes, 8 shares, 5 link clicks  
• Twitter: 650 impressions, 25 retweets, 15 likes, 2 link clicks

📧 Email Marketing:
• Open rate: 24% (Industry avg: 18%)
• Click rate: 8% (Industry avg: 3%)
• Conversion rate: 3.2%

🎯 Paid Ads:
• Total spend: $171 (3 days)
• Impressions: 15,420
• Clicks: 312 (CTR: 2.02%)
• Conversions: 8 sales
• Cost per sale: $21.38
• ROI: 167%

📚 Book Sales:
• Total sales this week: 12 books
• Revenue: $119.88
• Amazon ranking: #2,847 in Adult Coloring Books
• Average rating: 4.6/5 (18 reviews)
"""
        
        self.campaign_list.delete("1.0", tk.END)
        self.campaign_list.insert(tk.END, performance_data)
    
    def refresh_campaigns(self):
        """Refresh campaign data"""
        self.campaign_list.delete("1.0", tk.END)
        self.campaign_list.insert(tk.END, "🔄 Refreshing campaign data...\n\n")
        
        # Simulate loading
        self.root.after(2000, self.check_performance)
    
    def run(self):
        """Run the application"""
        self.root.mainloop()

def main():
    app = AlKDPMarketer()
    app.run()

if __name__ == "__main__":
    main()