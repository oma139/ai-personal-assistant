from assistant import AIAssistant

assistant_name = "Atlas"

user_name = input("Enter your name: ").strip()

atlas = AIAssistant(assistant_name, user_name)

atlas.start()