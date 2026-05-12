import tkinter as tk
from chatbot import chatbot_response

def run_ui():
    def send_message(event=None):
        user_input = entry.get()

        if user_input.strip() == "":
            return

        response = chatbot_response(user_input)

        # User message in pink
        chat_log.insert(tk.END, "You: ", "user")
        chat_log.insert(tk.END, user_input + "\n")

        # Chatbot message in green
        chat_log.insert(tk.END, "Pixel: ", "bot")
        chat_log.insert(tk.END, response + "\n\n")

        entry.delete(0, tk.END)

    root = tk.Tk()
    root.title("Pixel")

    chat_log = tk.Text(root, height=34, width=137, font=("Arial", 14))
    chat_log.pack()
    # Text colors
    chat_log.tag_config("user", foreground="deeppink")
    chat_log.tag_config("bot", foreground="green")

    entry = tk.Entry(root, width=80)
    entry.pack()

    send_btn = tk.Button(root, text="Send", command=send_message)
    send_btn.pack()

    root.mainloop()