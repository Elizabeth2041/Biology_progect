import requests

url = "https://api.opentreeoflife.org/v3/taxonomy/taxon_info"
question = {"ott_id": 124230}    # наш вопрос: «кто записан под номером 124230?»

response = requests.post(url, json=question)
data = response.json()

print("Код ответа:", response.status_code)
print("Название:", data["name"])
print("Ранг:", data["rank"])
print("Номер в базе:", data["ott_id"])
print("Сколько у него устаревших названий:", len(data["synonyms"]))
print("Первые три:", data["synonyms"][:3])
