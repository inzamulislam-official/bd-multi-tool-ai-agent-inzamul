from agent.agent_executor import agent_executor


def main():
    print("\nBangladesh Multi Tool AI Agent\n")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        result = agent_executor(user_input)

        print("\nAssistant:")
        print(result)
        print()


if __name__ == "__main__":
    main()