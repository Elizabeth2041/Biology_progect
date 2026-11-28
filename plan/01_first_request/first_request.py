import requests

url = "https://api.opentreeoflife.org/v3/tree_of_life/about"

response = requests.post(url)

print("Код ответа:", response.status_code)
print("Текст ответа:")
print(response.text)
