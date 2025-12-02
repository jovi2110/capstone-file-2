import requests

url = "http://127.0.0.1:5000/summarize"
data = {"url": "https://www.youtube.com/watch?v=Gv9_4yMHFhI"}

response = requests.post(url, json=data)
print(response.json())  # Should print the predefined summary
