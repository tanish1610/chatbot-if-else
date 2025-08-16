# Task 8: Rule-based Chatbot using if-else

print("🤖 ChatBot: Hi! I'm ChatBot 1.0. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower().strip()  # convert to lowercase & remove spaces
    
    # Exit condition
    if user_input in ["bye", "exit", "quit"]:
        print("🤖 ChatBot: Goodbye! Have a nice day! 😊")
        break
    
    # Greetings
    elif user_input in ["hi", "hello", "hey"]:
        print("🤖 ChatBot: Hello there! How can I help you?")
    
    # Asking name
    elif "your name" in user_input:
        print("🤖 ChatBot: I'm ChatBot 1.0, your friendly assistant.")
    
    # Asking how are you
    elif "how are you" in user_input:
        print("🤖 ChatBot: I'm just code, but I’m doing great! What about you?")
    
    # Asking about weather
    elif "weather" in user_input:
        print("🤖 ChatBot: I can’t check the weather, but it’s always sunny in my code! ☀️")
    
    # Asking for help
    elif "help" in user_input:
        print("🤖 ChatBot: Sure! You can ask me about greetings, my name, or just chat.")
    
    # Default response
    else:
        print("🤖 ChatBot: I don’t understand that yet. Can you rephrase?")
