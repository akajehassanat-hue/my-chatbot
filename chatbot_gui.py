import tkinter as tk
from tkinter import scrolledtext
import sqlite3


def connect_db():
    conn = sqlite3.connect("chatbot.db")
    return conn, conn.cursor()


def get_response(user_input):
    conn, cursor = connect_db()
    cursor.execute("SELECT answer FROM chatbot_data WHERE question LIKE ?", ('%' + user_input + '%',))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None


def teach_chatbot(question, answer):
    conn, cursor = connect_db()
    cursor.execute("INSERT INTO chatbot_data (question, answer) VALUES (?, ?)", (question, answer))
    conn.commit()
    conn.close()


root = tk.Tk()
root.title("🧠 yusuf Chatbot")
root.geometry("500x600")
root.configure(bg="#1e1e1e")


chat_box = scrolledtext.ScrolledText(root, wrap=tk.WORD, state='disabled',
                                     bg="#252526", fg="white", font=("Arial", 11))
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)


entry_frame = tk.Frame(root, bg="#1e1e1e")
entry_frame.pack(fill=tk.X, padx=10, pady=10)

entry = tk.Entry(entry_frame, bg="#333", fg="white", font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))


def send_message(event=None):
    user_input = entry.get().strip().lower()
    if user_input == "":
        return

    chat_box.config(state='normal')
    chat_box.insert(tk.END, f"You: {user_input}\n", "user")
    chat_box.config(state='disabled')
    entry.delete(0, tk.END)

    if user_input == "bye":
        bot_reply = "Goodbye! 👋"
        display_bot_message(bot_reply)
        root.after(2000, root.destroy)
        return

    response = get_response(user_input)
    if response:
        display_bot_message(response)
    else:
        display_bot_message("I don’t know how to respond to that yet 😕")
        root.after(500, lambda: ask_to_teach(user_input))

def ask_to_teach(question):
    def save_new_answer():
        new_answer = teach_entry.get().strip()
        if new_answer:
            teach_chatbot(question, new_answer)
            display_bot_message("Thanks! I’ll remember that. 🧠")
            teach_window.destroy()

    teach_window = tk.Toplevel(root)
    teach_window.title("Teach Chatbot")
    teach_window.geometry("400x150")
    tk.Label(teach_window, text="Teach me a reply:", font=("Arial", 11)).pack(pady=10)
    teach_entry = tk.Entry(teach_window, width=50)
    teach_entry.pack(pady=5)
    tk.Button(teach_window, text="Save", command=save_new_answer).pack(pady=10)

def display_bot_message(message):
    chat_box.config(state='normal')
    chat_box.insert(tk.END, f"Bot: {message}\n\n", "bot")
    chat_box.config(state='disabled')
    chat_box.see(tk.END)

send_button = tk.Button(entry_frame, text="Send", command=send_message,
                        bg="#0078D7", fg="white", font=("Arial", 11, "bold"), width=8)
send_button.pack(side=tk.RIGHT)

entry.bind("<Return>", send_message)


chat_box.tag_config("user", foreground="#4FC3F7", font=("Arial", 11, "bold"))
chat_box.tag_config("bot", foreground="#A5D6A7", font=("Arial", 11))


display_bot_message("Hello! I’m your chatbot. Type something to begin 😊")
root.mainloop()
