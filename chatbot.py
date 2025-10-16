import sqlite3


def get_response(user_input):
    conn = sqlite3.connect("chatbot.db")  
    cursor = conn.cursor()

    
    cursor.execute("SELECT answer FROM chatbot_data WHERE question LIKE ?", ('%' + user_input + '%',))
    result = cursor.fetchone()

    conn.close()  

    
    if result:
        return result[0]
    else:

        return "I don’t understand that yet. Try teaching me later!"

print("🤖 Chatbot is ready! (type 'bye' to exit)")
print("-----------------------------------------")


while True:
    user_input = input("You: ").lower()  

    if user_input == "bye":
        print("Bot: Goodbye! 👋")
        break

    response = get_response(user_input)
    print("Bot:", response)
