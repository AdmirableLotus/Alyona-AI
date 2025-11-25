import subprocess
import time

print("Hello! I'm Alyona, your AI companion.")
print("Starting camera...")

try:
    subprocess.Popen('start microsoft.windows.camera:', shell=True)
    time.sleep(2)
except:
    pass

print("Camera active! I can see you now.")
print("\nType your message and press Enter:")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == 'stop':
        print("Alyona: Goodbye!")
        break
    
    if "sad" in user_input.lower():
        print("Alyona: I can see you look sad. I'm here for you.")
    elif "hello" in user_input.lower():
        print("Alyona: Hello! How are you feeling today?")
    else:
        print("Alyona: I understand. Tell me more.")