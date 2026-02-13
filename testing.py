import requests

url = "https://fastapi-trial-l098.onrender.com"
files = {"file": open("./kumaresan-resume.pdf", "rb")}  # rb = read binary
response = requests.post(url, files=files)

print(response.json())