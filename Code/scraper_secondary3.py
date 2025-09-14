import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd
from selenium import webdriver

baseurl = "https://www.landconflictwatch.org/conflicts/residents-oppose-waste-disposal-plant-in-bhandut-gujarat#"

response = requests.get(baseurl)
soup = BeautifulSoup(response.text, "html.parser")

L = []
data = {}

seen = set()
fields = soup.find("div", class_="conflicts_summary w-richtext")
links = fields.find_all("a", href = True )
for link in links:
    href = link.get("href")
    full_url = urljoin(baseurl, href)
    if full_url not in seen:
        seen.add(full_url)
        L.append(full_url)

for i in range(len(L)):
    data1 = []
    url1 = L[i]
    response = requests.get(url1)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    fields = soup.find("h1", class_="HNMDR")
    key = fields.get_text(strip=True)
    data1.append({"heading": key})

    fields = soup.find_all("div", class_="_s30J clearfix")
    T = []
    for field in fields:
        key = field.get_text(strip=True)
        if len(key) > 40:
            T.append(key)
    data1.append({"article": T})
    print(data1)
    
    data[L[i]] = data1

df = pd.DataFrame(data)
df.to_csv("secondary_sources_output_residents_oppose_wastedisposalplant.csv", index=False, encoding='utf-8-sig')

print("Scraping completed. Data saved to 'secondary_sources_output_farmers_unhappy.csv'")