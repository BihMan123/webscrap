from bs4 import BeautifulSoup
import requests

url = "https://r64vsk.lv/"
response = requests.get(url)

print(response.status_code)
html_kods = response.text

soup = BeautifulSoup(html_kods, 'html.parser')
text = soup.find('p').text
textPaRind = text.split("\n")
for i in textPaRind:

    if "11.INZ" in i:
        print(i)
