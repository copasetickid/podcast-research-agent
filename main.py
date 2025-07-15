import config
from conversation_manager import ConversationManager

def main():
    # Print app info
    print(f"Starting {config.APP_NAME}")
    if config.DEBUG_MODE:
        print("Debug mode: ON")
    
    # Create and start conversation
    manager = ConversationManager()
    manager.start_conversation()

# This runs when you execute the script
if __name__ == "__main__":
    main()