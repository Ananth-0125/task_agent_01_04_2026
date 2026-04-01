from agent import agent

while True:
    query = input("\nAsk something about the PDF (or type 'exit'): ").strip()

    if query.lower() == "exit":
        break

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })

    print("\nAnswer:\n", result["messages"][-1].content)