from agent import ask_agent

print("=== AI Customer Support Agent ===")

while True:

    question = input("\nCustomer: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    answer = ask_agent(question)

    print("\nAgent:")
    print(answer)