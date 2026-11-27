# Visual Studio 2026 Handbook — Chapter 22

Python examples for Chapter 22 of the *Visual Studio 2026 Handbook*. This repository includes a command-line chatbot and a short example that sends a prompt to a local Ollama model.

## Examples

- `chatbot.py` — interactive chatbot that keeps recent conversation history.
- `example22_1.py` — sends a single prompt and prints the response.

Both scripts send requests to Ollama at `http://localhost:11434/api/chat`. Make sure Ollama is installed and running locally, and that the model you want to use is available.

## Run

Run the single-prompt example:

```bash
python example22_1.py
```

Start the interactive chatbot:

```bash
python chatbot.py
```

The chatbot uses `qwen3.5:4b` by default. You can select another installed Ollama model by setting `OLLAMA_MODEL` before launching it:

```bash
OLLAMA_MODEL=your-model-name python chatbot.py
```

At the chatbot prompt, type `quit` to exit.
