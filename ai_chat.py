import ollama

history = [
    {"role": "system", "content": "You are a python teacher. answer in short, simple sentences. If you don't know the answer, say 'I don't know'."}
]

while True:
    text = input("You: ")

    if text.lower() == "bye":
        break

    history.append({"role": "user", "content": text})

    response = ollama.chat(model="llama3.2:3b",messages = history)
    reply = response['message']['content']

    history.append({"role": "assistant", "content": reply})

    print("bot: ", reply)
