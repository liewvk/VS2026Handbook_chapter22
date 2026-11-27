
import json
import os
from urllib.request import Request, urlopen
from urllib.error import URLError

model = os.getenv("OLLAMA_MODEL", "qwen3.5:4b")

messages = [
    {
        "role": "system",
        "content": "You are a concise, helpful tutor."
    }
]

while True:
    user = input("You (quit to exit): ").strip()

    if user.lower() == "quit":
        break

    if not user:
        continue

    messages.append({
        "role": "user",
        "content": user
    })

    body = json.dumps({
        "model": model,
        "messages": messages,
        "stream": False
    }).encode("utf-8")

    request = Request(
        "http://localhost:11434/api/chat",
        body,
        {"Content-Type": "application/json"}
    )

    try:
        with urlopen(request, timeout=120) as response:
            result = json.load(response)

        answer = result["message"]["content"]

        print("AI:", answer)

        messages.append({
            "role": "assistant",
            "content": answer
        })

        # Keep system message and last 10 messages
        messages = messages[:1] + messages[-10:]

    except (URLError, KeyError, ValueError) as exc:
        print("Request failed:", exc)

        # Remove the failed user message
        messages.pop()
