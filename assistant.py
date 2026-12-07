from memory import save_history, load_history


class AIAssistant:

    RESPONSES = {
        "hello": "Hello! How can I help you?",
        "good morning": "Good morning! Have a great day!",
        "how are you": "I'm doing great!",
        "help": "Try hello, history, clear, or exit.",
    }

    def __init__(self, assistant_name, user_name):
        self.assistant_name = assistant_name
        self.user_name = user_name

        self.version = "0.3"

        self.conversation_history = load_history()
        self.message_count = 0
        self.is_running = True

    def greet(self):
        print(f"{self.assistant_name}: Hello {self.user_name}!")
        print(
            f"I have loaded {len(self.conversation_history)} "
            "previous messages."
        )

    def process_message(self, message):
        message = message.lower().strip("?!. ")

        if message == "what is your name":
            return f"My name is {self.assistant_name}."

        return self.RESPONSES.get(message, "I don't understand that yet.")

    def show_history(self):
        print("\n--- Conversation History ---")

        if not self.conversation_history:
            print("No previous messages.")
            return

        for message in self.conversation_history:
            print(message)

    def clear_history(self):
        self.conversation_history.clear()
        save_history(self.conversation_history)
        print("Conversation history cleared!")

    def start(self):
        self.greet()

        while self.is_running:

            try:
                user_message = input(f"{self.user_name}: ").strip()
            except (KeyboardInterrupt, EOFError):
                print(f"\n{self.assistant_name}: Goodbye!")
                break

            if not user_message:
                continue

            if user_message.lower() == "exit":
                print(f"{self.assistant_name}: Goodbye!")
                self.is_running = False

            elif user_message.lower() == "history":
                self.show_history()

            elif user_message.lower() == "clear":
                self.clear_history()

            else:
                self.conversation_history.append(user_message)
                self.message_count += 1

                response = self.process_message(user_message)
                print(f"{self.assistant_name}: {response}")

                save_history(self.conversation_history)