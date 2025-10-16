import sqlite3

conn = sqlite3.connect("chatbot.db")
cursor = conn.cursor()

new_q = input("Enter a new question: ").lower()
new_a = input("Enter the answer: ")

cursor.execute("INSERT INTO chatbot_data (question, answer) VALUES (?, ?)", (new_q, new_a))
conn.commit()
conn.close()

print("✅ New question and answer added successfully!")
