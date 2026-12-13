import ollama



history = [] 

while True: 
    question = input("Ask: ")
    if question == "quit": 
        break 
    history.append({"role": "user", "content": question})
    reply = ollama.chat(
        model="qwen3:4b",
        messages = history
    )
    history.append({"role": "assistant", "content": reply.message.content})
    print(reply.message.content)