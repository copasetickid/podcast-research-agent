class ConversationManager:
    def __init__(self):
        # Set up initial state
        self.running = True
        
    def start_conversation(self):
        # Print welcome message
        print("Hello! I'm your podcast research assistant.")
        print("Ask me to find podcast episodes for you, or type 'quit' to exit.")
        # Start the main loop
        self.conversation_loop()
        
    def conversation_loop(self):
        # Main while loop that keeps running
        # Get input → check if quit → respond → repeat
        while self.running:
            user_input = self.get_user_input()

            if self.should_quit(user_input):
                print("Goodbye! Happy podcast listening!!")
                break
            else:
                response = self.generate_response(user_input)
                print(response)

        
    def get_user_input(self):
        # Use input() to get what user types
        # Return the text
        return input("You: ").strip()
    
        
    def should_quit(self, message):
        # Check if message contains quit words
        # Return True or False
        quit_words = ['quit', 'exit', 'bye', 'goodbye']
        message_lower = message.lower()
        
        for word in quit_words:
            if word in message_lower:
                self.running = False
                return True
        return False
        
    def generate_response(self, user_message):
        # For now: simple responses
        # Return a string to show user
        return "I heard you say: " + user_message