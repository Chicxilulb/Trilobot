import requests

WEBHOOK_URL = "https://discord.com/api/webhooks/1577344979016093746/EVpB7yM3zHXqoTEqxxr6mMONJLHc5LuzENU_YCH8fPDv9Dbz2wEjsu9gd7jwLK4o-w34"

data = {
    "content": "Hello from Python!"
    }

response = requests.post(WEBHOOK_URL, json=data)

if response.status_code == 204:
  print("Message sent successfully!")
else:
  print(f"Failed to send: {response.status_code}")
