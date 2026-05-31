from dotenv import load_dotenv

load_dotenv()

from agent.agent import SQLAgent

agent = SQLAgent()

while True:
    question = input("\nQuery > ")

    if question.lower() == "exit":
        break

    try:
        result = agent.run(question)

        print("\nResult:")

        for row in result:
            print(row)

    except Exception as e:
        print(e)
