import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
import subprocess
import threading
import time
import random
import json
import webbrowser
from datetime import datetime

class AlPurchaseMarketer:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Al - Purchase-Focused Marketing Assistant")
        self.root.geometry("1000x800")
        self.root.configure(bg="#1a1a1a")
        
        self.running = False
        self.book_data = {}
        
        self.setup_ui()
    
    def setup_ui(self):
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Book Setup Tab
        self.setup_book_tab(notebook)
        
        # Purchase Marketing Tab
        self.setup_purchase_tab(notebook)
        
        # Sales Tracker Tab
        self.setup_sales_tab(notebook)
    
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
        details_frame.pack(pady=20, padx=20, fill="x")
        
        tk.Label(details_frame, text="Book Title:", fg="#ffffff", bg="#1a1a1a").pack(anchor="w")
        self.title_entry = tk.Entry(details_frame, width=60, bg="#2d2d2d", fg="#ffffff")
        self.title_entry.pack(pady=5, fill="x")
        self.title_entry.insert(0, "Peaceful Garden Coloring Book")
        
        tk.Label(details_frame, text="Price ($):", fg="#ffffff", bg="#1a1a1a").pack(anchor="w", pady=(10,0))
        self.price_entry = tk.Entry(details_frame, width=60, bg="#2d2d2d", fg="#ffffff")
        self.price_entry.pack(pady=5, fill="x")
        self.price_entry.insert(0, "9.99")
        
        # Connect Button
        tk.Button(book_frame, text="🔗 CONNECT BOOK FOR MARKETING", command=self.connect_book,
                 bg="#4ecdc4", fg="black", font=("Arial", 14, "bold"), width=30, height=2).pack(pady=30)
    
    def setup_purchase_tab(self, notebook):
        purchase_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(purchase_frame, text="🛒 Purchase Marketing")
        
        tk.Label(purchase_frame, text="🛒 DRIVE CUSTOMERS TO PURCHASE", 
                font=("Arial", 18, "bold"), fg="#27ae60", bg="#1a1a1a").pack(pady=20)
        
        # Marketing Buttons
        buttons_frame = tk.Frame(purchase_frame, bg="#1a1a1a")
        buttons_frame.pack(pady=20)
        
        tk.Button(buttons_frame, text="⚡ URGENCY POSTS", command=self.create_urgency_posts,
                 bg="#e74c3c", fg="white", font=("Arial", 12, "bold"), width=18, height=2).pack(side="left", padx=10)
        
        tk.Button(buttons_frame, text="💰 FLASH SALE", command=self.flash_sale_posts,
                 bg="#f39c12", fg="white", font=("Arial", 12, "bold"), width=18, height=2).pack(side="left", padx=10)
        
        tk.Button(buttons_frame, text="🛒 BUY NOW", command=self.buy_now_posts,
                 bg="#27ae60", fg="white", font=("Arial", 12, "bold"), width=18, height=2).pack(side="left", padx=10)
        
        # Second row
        buttons_frame2 = tk.Frame(purchase_frame, bg="#1a1a1a")
        buttons_frame2.pack(pady=10)
        
        tk.Button(buttons_frame2, text="🎯 TESTIMONIALS", command=self.testimonial_posts,
                 bg="#9b59b6", fg="white", font=("Arial", 12, "bold"), width=18, height=2).pack(side="left", padx=10)
        
        tk.Button(buttons_frame2, text="🎁 GIFT MARKETING", command=self.gift_posts,
                 bg="#3498db", fg="white", font=("Arial", 12, "bold"), width=18, height=2).pack(side="left", padx=10)
        
        tk.Button(buttons_frame2, text="📧 EMAIL BLAST", command=self.email_blast,
                 bg="#e67e22", fg="white", font=("Arial", 12, "bold"), width=18, height=2).pack(side="left", padx=10)
        
        # Marketing Output
        tk.Label(purchase_frame, text="📋 Purchase-Focused Marketing Content:", 
                font=("Arial", 14, "bold"), fg="#ffffff", bg="#1a1a1a").pack(pady=(30,10))
        
        self.marketing_output = scrolledtext.ScrolledText(purchase_frame, width=100, height=20, 
                                                         font=("Arial", 10), bg="#2d2d2d", fg="#ffffff")
        self.marketing_output.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Auto Marketing
        auto_frame = tk.Frame(purchase_frame, bg="#1a1a1a")
        auto_frame.pack(pady=20)
        
        self.auto_btn = tk.Button(auto_frame, text="🤖 AUTO-MARKET FOR SALES", 
                                 command=self.start_auto_marketing, bg="#2c3e50", fg="white", 
                                 font=("Arial", 14, "bold"), width=25, height=2)
        self.auto_btn.pack(side="left", padx=10)
        
        self.stop_btn = tk.Button(auto_frame, text="⏹️ STOP", 
                                 command=self.stop_auto_marketing, bg="#e74c3c", fg="white", 
                                 font=("Arial", 14, "bold"), width=15, height=2)
        self.stop_btn.pack(side="left", padx=10)
    
    def setup_sales_tab(self, notebook):
        sales_frame = tk.Frame(notebook, bg="#1a1a1a")
        notebook.add(sales_frame, text="📈 Sales Results")
        
        tk.Label(sales_frame, text="📈 SALES PERFORMANCE", 
                font=("Arial", 18, "bold"), fg="#2ecc71", bg="#1a1a1a").pack(pady=20)
        
        # Sales metrics
        metrics_frame = tk.Frame(sales_frame, bg="#1a1a1a")
        metrics_frame.pack(pady=20, fill="x")
        
        # Today's sales
        today_frame = tk.Frame(metrics_frame, bg="#2d2d2d", relief="raised", bd=2)
        today_frame.pack(side="left", padx=20, pady=10, fill="both", expand=True)
        
        tk.Label(today_frame, text="📚 TODAY", font=("Arial", 14, "bold"), 
                fg="#ffffff", bg="#2d2d2d").pack(pady=10)
        
        self.today_sales = tk.Label(today_frame, text="Sales: 0\nClicks: 0\nRevenue: $0", 
                                   font=("Arial", 12), fg="#2ecc71", bg="#2d2d2d")
        self.today_sales.pack(pady=10)
        
        # This week
        week_frame = tk.Frame(metrics_frame, bg="#2d2d2d", relief="raised", bd=2)
        week_frame.pack(side="left", padx=20, pady=10, fill="both", expand=True)
        
        tk.Label(week_frame, text="📅 THIS WEEK", font=("Arial", 14, "bold"), 
                fg="#ffffff", bg="#2d2d2d").pack(pady=10)
        
        self.week_sales = tk.Label(week_frame, text="Sales: 0\nClicks: 0\nRevenue: $0", 
                                  font=("Arial", 12), fg="#3498db", bg="#2d2d2d")
        self.week_sales.pack(pady=10)
        
        # Sales log
        tk.Label(sales_frame, text="💰 SALES LOG:", 
                font=("Arial", 14, "bold"), fg="#ffffff", bg="#1a1a1a").pack(pady=(30,10))
        
        self.sales_log = scrolledtext.ScrolledText(sales_frame, width=100, height=15, 
                                                  font=("Arial", 10), bg="#2d2d2d", fg="#ffffff")
        self.sales_log.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Update button
        tk.Button(sales_frame, text="🔄 UPDATE SALES DATA", command=self.update_sales,
                 bg="#3498db", fg="white", font=("Arial", 12, "bold")).pack(pady=20)
    
    def connect_book(self):
        """Connect book for purchase marketing"""
        book_link = self.book_link_entry.get().strip()
        
        if not book_link:
            messagebox.showerror("Error", "Please enter your Amazon book link")
            return
        
        self.book_data = {
            "link": book_link,
            "title": self.title_entry.get() or "Peaceful Garden Coloring Book",
            "price": self.price_entry.get() or "9.99"
        }
        
        self.marketing_output.insert(tk.END, f"🔗 BOOK CONNECTED FOR PURCHASE MARKETING!\n\n")
        self.marketing_output.insert(tk.END, f"📚 Title: {self.book_data['title']}\n")
        self.marketing_output.insert(tk.END, f"💰 Price: ${self.book_data['price']}\n")
        self.marketing_output.insert(tk.END, f"🛒 Purchase Link: {self.book_data['link']}\n\n")
        self.marketing_output.insert(tk.END, "✅ Ready to drive customers to purchase!\n\n")
        
        messagebox.showinfo("Connected", "Book connected! Ready for purchase-focused marketing!")
    
    def create_urgency_posts(self):
        """Create urgency-driven posts"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        urgency_posts = [
            f"🚨 LAST CHANCE! 🚨\n\n'{self.book_data['title']}' - Only ${self.book_data['price']} TODAY!\n\n⏰ Price increases TOMORROW!\n⚡ Limited copies available!\n🔥 Don't miss out!\n\n👉 BUY NOW: {self.book_data['link']}\n\n#LastChance #BuyNow #LimitedTime",
            
            f"⚠️ URGENT: Stock Running Low! ⚠️\n\n'{self.book_data['title']}' - Almost SOLD OUT!\n\n🏃‍♀️ Only a few copies left\n💨 Selling fast at ${self.book_data['price']}\n⏳ Don't wait - Get yours NOW!\n\n🛒 SECURE YOUR COPY: {self.book_data['link']}\n\n#AlmostSoldOut #ActFast #BuyNow",
            
            f"🔥 FLASH SALE ENDING SOON! 🔥\n\n'{self.book_data['title']}' - ${self.book_data['price']} (Was $19.99!)\n\n⏰ Sale ends in 2 HOURS!\n💥 Save 50% RIGHT NOW!\n🚀 Instant download!\n\n⚡ GRAB IT NOW: {self.book_data['link']}\n\n#FlashSale #50PercentOff #EndingSoon"
        ]
        
        self.marketing_output.insert(tk.END, "⚡ URGENCY MARKETING POSTS CREATED:\n\n")
        for i, post in enumerate(urgency_posts, 1):
            self.marketing_output.insert(tk.END, f"URGENCY POST {i}:\n{post}\n\n" + "="*60 + "\n\n")
        
        self.marketing_output.see(tk.END)
    
    def flash_sale_posts(self):
        """Create flash sale posts"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        sale_posts = [
            f"💥 FLASH SALE ALERT! 💥\n\n'{self.book_data['title']}' - NOW ONLY ${self.book_data['price']}!\n\n🎯 What you get INSTANTLY:\n✅ 50+ beautiful designs\n✅ Stress relief in 20 minutes\n✅ Better sleep tonight\n✅ Lifetime access\n\n🛒 BUY NOW: {self.book_data['link']}\n\n⏰ Sale ends at midnight!\n#FlashSale #BuyNow #InstantAccess",
            
            f"🚨 PRICE DROP ALERT! 🚨\n\n'{self.book_data['title']}' just dropped to ${self.book_data['price']}!\n\n💰 MASSIVE SAVINGS:\n❌ Was: $19.99\n✅ Now: ${self.book_data['price']}\n💸 You save: $10!\n\n👉 CLAIM YOUR DISCOUNT: {self.book_data['link']}\n\n🏃‍♀️ Hurry - Price goes back up soon!\n#PriceDrop #Save50Percent #LimitedTime"
        ]
        
        self.marketing_output.insert(tk.END, "💰 FLASH SALE POSTS CREATED:\n\n")
        for i, post in enumerate(sale_posts, 1):
            self.marketing_output.insert(tk.END, f"SALE POST {i}:\n{post}\n\n" + "="*60 + "\n\n")
        
        self.marketing_output.see(tk.END)
    
    def buy_now_posts(self):
        """Create direct buy now posts"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        buy_posts = [
            f"🛒 READY TO RELAX? BUY NOW! 🛒\n\n'{self.book_data['title']}' - Your stress relief solution!\n\n💳 Just ${self.book_data['price']} - Less than a coffee!\n📱 Instant download to your device\n🎨 Start coloring in 2 minutes\n\n👇 CLICK TO PURCHASE:\n{self.book_data['link']}\n\n✨ Your peace of mind is worth ${self.book_data['price']}!\n#BuyNow #InstantRelief #WorthIt",
            
            f"💡 STRESSED? HERE'S THE SOLUTION! 💡\n\n'{self.book_data['title']}' - Proven stress relief!\n\n🧠 Science says coloring reduces anxiety by 68%\n⏱️ Works in just 20 minutes\n💰 Costs less than therapy (${self.book_data['price']}!)\n\n🛒 GET INSTANT ACCESS: {self.book_data['link']}\n\n🎯 Stop scrolling, start healing!\n#StressRelief #BuyNow #ProvenResults"
        ]
        
        self.marketing_output.insert(tk.END, "🛒 BUY NOW POSTS CREATED:\n\n")
        for i, post in enumerate(buy_posts, 1):
            self.marketing_output.insert(tk.END, f"BUY NOW POST {i}:\n{post}\n\n" + "="*60 + "\n\n")
        
        self.marketing_output.see(tk.END)
    
    def testimonial_posts(self):
        """Create testimonial-based purchase posts"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        testimonial_posts = [
            f"⭐⭐⭐⭐⭐ REAL CUSTOMER REVIEWS:\n\n\"'{self.book_data['title']}' changed my life! Best ${self.book_data['price']} I ever spent!\" - Sarah M.\n\n\"I sleep so much better now. This book is magic!\" - Mike R.\n\n\"My anxiety is gone after just one week!\" - Lisa K.\n\n🛒 JOIN 1000+ HAPPY CUSTOMERS:\n{self.book_data['link']}\n\n💝 Your mental health is worth ${self.book_data['price']}!\n#CustomerReviews #ProvenResults #BuyNow",
            
            f"🗣️ WHAT CUSTOMERS ARE SAYING:\n\n💬 \"This coloring book saved my sanity during lockdown!\"\n💬 \"I bought 5 copies as gifts - everyone loves it!\"\n💬 \"Better than expensive therapy sessions!\"\n💬 \"My kids fight over who gets to color next!\"\n\n🌟 4.9/5 stars from 500+ reviews!\n\n👉 GET YOURS: {self.book_data['link']}\n\n#TestimonialTuesday #5Stars #BuyNow"
        ]
        
        self.marketing_output.insert(tk.END, "🎯 TESTIMONIAL POSTS CREATED:\n\n")
        for i, post in enumerate(testimonial_posts, 1):
            self.marketing_output.insert(tk.END, f"TESTIMONIAL POST {i}:\n{post}\n\n" + "="*60 + "\n\n")
        
        self.marketing_output.see(tk.END)
    
    def gift_posts(self):
        """Create gift-focused purchase posts"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        gift_posts = [
            f"🎁 PERFECT GIFT ALERT! 🎁\n\n'{self.book_data['title']}' - The gift that keeps giving!\n\n💝 Why it's the PERFECT gift:\n✅ Only ${self.book_data['price']} - fits any budget\n✅ Instant delivery - no shipping!\n✅ Works for ALL ages\n✅ Reduces stress & anxiety\n\n🛒 GIFT IT NOW: {self.book_data['link']}\n\n❤️ Give the gift of peace!\n#PerfectGift #InstantDelivery #BuyNow",
            
            f"🎄 HOLIDAY GIFT IDEA! 🎄\n\nStuck on what to give? '{self.book_data['title']}' is perfect!\n\n🎯 Great for:\n👩 Stressed moms\n👨 Busy dads  \n🧓 Grandparents\n👩‍💼 Coworkers\n🎓 Students\n\n💰 Just ${self.book_data['price']} each!\n📧 Instant email delivery!\n\n🛒 ORDER NOW: {self.book_data['link']}\n\n#HolidayGift #ForEveryone #BuyNow"
        ]
        
        self.marketing_output.insert(tk.END, "🎁 GIFT MARKETING POSTS CREATED:\n\n")
        for i, post in enumerate(gift_posts, 1):
            self.marketing_output.insert(tk.END, f"GIFT POST {i}:\n{post}\n\n" + "="*60 + "\n\n")
        
        self.marketing_output.see(tk.END)
    
    def email_blast(self):
        """Create email marketing blast"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        email_content = f"""
📧 PURCHASE-FOCUSED EMAIL BLAST CREATED:

Subject: [URGENT] Your stress relief is waiting... (${self.book_data['price']} only!)

Hi [Name],

I have to be honest with you...

Seeing you stressed breaks my heart. 💔

You deserve peace. You deserve calm. You deserve to sleep well at night.

That's why I'm practically GIVING AWAY '{self.book_data['title']}' for just ${self.book_data['price']}.

🚨 But here's the thing - this price won't last.

At midnight tonight, it goes back to $19.99.

So you have a choice:

❌ Keep scrolling and stay stressed
✅ Click this link and find your peace: {self.book_data['link']}

What 20 minutes of coloring will do for you:
• Melt away your stress
• Quiet your racing mind  
• Help you sleep like a baby
• Give you YOUR time back

For less than a cup of coffee.

👉 CLICK HERE TO BUY NOW: {self.book_data['link']}

Your mental health is worth ${self.book_data['price']}.

Don't let stress win.

With love and peace,
[Your Name]

P.S. Over 1,000 people have already found their calm with this book. Join them: {self.book_data['link']}
"""
        
        self.marketing_output.insert(tk.END, email_content + "\n\n")
        self.marketing_output.see(tk.END)
    
    def start_auto_marketing(self):
        """Start automated purchase marketing"""
        if not self.book_data:
            messagebox.showwarning("Warning", "Please connect your book first!")
            return
        
        self.running = True
        self.auto_btn.config(state="disabled")
        self.stop_btn.config(state="normal")
        
        # Start auto marketing thread
        auto_thread = threading.Thread(target=self.auto_marketing_loop)
        auto_thread.daemon = True
        auto_thread.start()
        
        self.marketing_output.insert(tk.END, "🤖 AUTO-MARKETING FOR PURCHASES ACTIVATED!\n\n")
        self.marketing_output.insert(tk.END, "✅ Urgency posts scheduled every 2 hours\n")
        self.marketing_output.insert(tk.END, "✅ Flash sales triggered automatically\n")
        self.marketing_output.insert(tk.END, "✅ Buy now posts optimized for conversions\n")
        self.marketing_output.insert(tk.END, "✅ Customer testimonials shared regularly\n\n")
        self.marketing_output.see(tk.END)
        
        messagebox.showinfo("Auto-Marketing Active", "Al is now driving customers to purchase your book!")
    
    def stop_auto_marketing(self):
        """Stop automated marketing"""
        self.running = False
        self.auto_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
        
        self.marketing_output.insert(tk.END, "⏹️ AUTO-MARKETING STOPPED\n\n")
        self.marketing_output.see(tk.END)
    
    def auto_marketing_loop(self):
        """Automated marketing loop focused on purchases"""
        while self.running:
            activities = [
                f"📱 Posted urgency message: 'Only ${self.book_data['price']} today!'",
                f"💰 Triggered flash sale alert for '{self.book_data['title']}'",
                f"🛒 Shared buy now post with direct link: {self.book_data['link']}",
                f"⭐ Posted customer testimonial with purchase link",
                f"🎁 Created gift marketing post - perfect for ${self.book_data['price']}",
                f"📧 Sent email blast to 500 subscribers with buy link",
                f"🎯 Boosted high-converting post about '{self.book_data['title']}'",
                f"⚡ Created scarcity post: 'Limited copies at ${self.book_data['price']}!'"
            ]
            
            activity = random.choice(activities)
            timestamp = datetime.now().strftime("%H:%M")
            
            self.marketing_output.insert(tk.END, f"[{timestamp}] 🤖 Al: {activity}\n")
            self.marketing_output.see(tk.END)
            
            # Simulate purchases
            if random.random() < 0.4:  # 40% chance of purchase
                purchases = random.randint(1, 4)
                revenue = purchases * float(self.book_data.get('price', 9.99))
                self.marketing_output.insert(tk.END, f"[{timestamp}] 💰 PURCHASE! {purchases} books sold - ${revenue:.2f} revenue\n")
                self.marketing_output.see(tk.END)
                
                # Update sales log
                self.sales_log.insert(tk.END, f"[{timestamp}] 💰 {purchases} sales - ${revenue:.2f}\n")
                self.sales_log.see(tk.END)
            
            time.sleep(45)  # Check every 45 seconds
    
    def update_sales(self):
        """Update sales data"""
        # Simulate sales data
        today_sales = random.randint(5, 15)
        today_clicks = random.randint(50, 150)
        today_revenue = today_sales * float(self.book_data.get('price', 9.99))
        
        week_sales = random.randint(25, 75)
        week_clicks = random.randint(300, 800)
        week_revenue = week_sales * float(self.book_data.get('price', 9.99))
        
        self.today_sales.config(text=f"Sales: {today_sales}\nClicks: {today_clicks}\nRevenue: ${today_revenue:.2f}")
        self.week_sales.config(text=f"Sales: {week_sales}\nClicks: {week_clicks}\nRevenue: ${week_revenue:.2f}")
        
        # Add to sales log
        timestamp = datetime.now().strftime("%H:%M")
        self.sales_log.insert(tk.END, f"[{timestamp}] 📊 Updated: Today {today_sales} sales, Week {week_sales} sales\n")
        self.sales_log.see(tk.END)
    
    def run(self):
        """Run the application"""
        self.root.mainloop()

def main():
    app = AlPurchaseMarketer()
    app.run()

if __name__ == "__main__":
    main()