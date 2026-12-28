import requests

city = input("Enter city (default Dhaka): ").strip() or "Dhaka"
url = f"https://wttr.in/{city}?format=3"
response = requests.get(url, timeout=10)
print("Weather Report:")
print(response.text)
