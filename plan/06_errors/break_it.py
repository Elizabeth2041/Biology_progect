"""Нарочно ломаем запросы, чтобы увидеть, как выглядят ошибки."""
import requests

API = "https://api.opentreeoflife.org/v3/"

print("1. Правильный запрос")
response = requests.post(API + "taxonomy/taxon_info", json={"ott_id": 124230}, timeout=30)
print("   код:", response.status_code)

print("2. Номер, которого нет в базе")
response = requests.post(API + "taxonomy/taxon_info", json={"ott_id": 999999999}, timeout=30)
print("   код:", response.status_code)
print("   текст:", response.text.strip())

print("3. Опечатка в адресе (taxon_inf вместо taxon_info)")
response = requests.post(API + "taxonomy/taxon_inf", json={"ott_id": 124230}, timeout=30)
print("   код:", response.status_code)

print("4. Сервер, которого не существует")
try:
    response = requests.post("https://net-takogo-servera.example/", timeout=5)
    print("   код:", response.status_code)
except requests.exceptions.RequestException as error:
    print("   ответа нет вообще. Тип ошибки:", type(error).__name__)
