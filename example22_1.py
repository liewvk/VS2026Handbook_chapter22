import json
from urllib.request import Request, urlopen
from urllib.error import URLError
payload = {'model': 'qwen3.5:4b', 'stream': False,
           'messages': [{'role': 'user', 'content': 'Explain Python loops in two sentences.'}]}
request = Request('http://localhost:11434/api/chat',
    data=json.dumps(payload).encode('utf-8'),
    headers={'Content-Type': 'application/json'}, method='POST')
try:
    with urlopen(request, timeout=120) as response:
        result = json.load(response)
    print(result['message']['content'])
except (URLError, TimeoutError) as error:
    print('Check Ollama and your installed model:', error)

