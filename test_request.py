import requests
url = "https://www.python.org"

response = requests.get(url, timeout=10)

print("Website:", url)
print("Status Code:" , response.status_code)

if response.status_code == 200:
    print("Connection successful. Request is working")

else:
    print("Connection Completed, but the website returned a non-200 status.")
