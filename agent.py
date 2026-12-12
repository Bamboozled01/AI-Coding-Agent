import ollama

question = input("Ask: ")
reply = ollama.chat(
    model="qwen3:4b",
    messages=[{"role": "user", "content": question}],
)
print(reply.message.content)