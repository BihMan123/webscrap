from bs4 import BeautifulSoup
import requests

url = "https://r64vsk.lv/kontakti"
response = requests.get(url)

print(response.status_code)
html_kods = response.text

soup = BeautifulSoup(html_kods, 'html.parser')
text = soup.find('address')
print(text.text)
