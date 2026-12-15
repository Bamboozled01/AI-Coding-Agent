import ollama



history = [] 

def read_file(path): 
    """Read the file at path and return its text."""    
    with open(path, encoding="utf-8") as f: 
        text = f.read()
    return text 



while True: 
    question = input("Ask: ")
    if question == "quit": 
        break 
    history.append({"role": "user", "content": question})
    reply = ollama.chat(
        model="qwen3:4b",
        messages = history,
        tools=[read_file]
    )
    print(reply.message.tool_calls)
    history.append({"role": "assistant", "content": reply.message.content})
    print(reply.message.content) 