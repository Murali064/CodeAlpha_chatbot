import tkinter as tk
from tkinter import scrolledtext

# --- Function to get bot response ---
def get_response(user_input):
    user_input = user_input.lower().strip()
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that."

# --- Function to handle sending a message ---
def send_message(event=None):
    user_input = entry.get()
    if user_input.strip() == "":
        return

    # Enable chat_area to insert text
    chat_area.config(state='normal')
    chat_area.insert(tk.END, "You: " + user_input + "\n")
    
    response = get_response(user_input)
    chat_area.insert(tk.END, "Bot: " + response + "\n\n")
    
    chat_area.config(state='disabled')  # Make it read-only again
    chat_area.yview(tk.END)  # Auto scroll to bottom

    entry.delete(0, tk.END)  # Clear the input

    if user_input.lower().strip() == "bye":
        root.after(1500, root.destroy)

# --- GUI Setup ---
root = tk.Tk()
root.title("Simple Chatbot")
root.geometry("400x450")

# Chat area (scrollable)
chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled', font=("Arial", 12))
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Text entry
entry = tk.Entry(root, font=("Arial", 12))
entry.pack(padx=10, pady=(0, 10), side=tk.LEFT, fill=tk.X, expand=True)
entry.bind("<Return>", send_message)

# Send button
send_button = tk.Button(root, text="Send", command=send_message, font=("Arial", 12))
send_button.pack(padx=10, pady=(0, 10), side=tk.RIGHT)

# Start main loop
root.mainloop()
