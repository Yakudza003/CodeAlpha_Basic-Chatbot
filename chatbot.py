def get_response(user_input):
    """
    Match user input to predefined responses.
    
    Args:
        user_input (str): The user's input message
        
    Returns:
        str: The chatbot's response
    """
    # Convert input to lowercase for case-insensitive matching
    user_input = user_input.lower().strip()
    
    # Define response mappings
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "I don't understand. Try saying 'hello', 'how are you', or 'bye'."


def run_chatbot():
    """
    Main chatbot function that runs the conversation loop.
    """
    print("Chatbot: Hello! I'm a simple chatbot. Type 'bye' to exit.")
    print("-" * 50)
    
    while True:
        # Get user input
        user_input = input("You: ")
        
        # Get and display response
        response = get_response(user_input)
        print(f"Chatbot: {response}")
        
        # Check if user wants to exit
        if user_input.lower().strip() == "bye":
            break
        
        print()  # Add blank line for better readability


if __name__ == "__main__":
    run_chatbot()
