from database import create_table, insert_chat, get_all_chats
from bot import get_response

def run_chatbot():
    print("🤖 Chatbot started (type 'bye' to exit)\n")

    create_table()

    while True:
        user_input = input("You: ")

        bot_reply = get_response(user_input)

        print("Bot:", bot_reply)

        insert_chat(user_input, bot_reply)

        if user_input.lower() == "bye":
            break

    print("\n📜 Chat History:")
    chats = get_all_chats()
    for chat in chats:
        print(chat)


if __name__ == "__main__":
    run_chatbot()
