import requests
import os

WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")





data = {
    "content": "Hello from Python!"
    }

response = requests.post(WEBHOOK_URL, json=data)

if response.status_code == 204:
  print("Message sent successfully!")
else:
  print(f"Failed to send: {response.status_code}")
