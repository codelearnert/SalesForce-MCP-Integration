from claudeAgent import run_agent

print("=== Salesforce CRM Assistant ===")
print("Type 'quit' to exit.")
print()

# this keeps track of the whole conversation
conversation_history = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("Goodbye!")
        break

    response = run_agent(user_input, conversation_history)

    print("AI:", response)
    print()

    # save the conversation to a file
    with open("conversation_log.txt", "a", encoding="utf-8") as f:
        f.write("You: " + user_input + "\n")
        f.write("AI: " + response + "\n\n")