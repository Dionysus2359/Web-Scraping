import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd
from selenium import webdriver

baseurl = "https://www.landconflictwatch.org/conflicts/kgp-kundli-ghaziabad-palwal-expressway#"

response = requests.get(baseurl)
soup = BeautifulSoup(response.text, "html.parser")

L = []

fields = soup.find("div", class_="conflicts_summary w-richtext")
links = fields.find_all("a", href = True )
for link in links:
    href = link.get("href")
    full_url = urljoin(baseurl, href)
    L.append(full_url)

# for first url
data1 = []
url1 = L[0]
response = requests.get(url1)
soup = BeautifulSoup(response.text, "html.parser")

fields = soup.find_all("h1", class_="post-header")
for field in fields:
    key = field.get_text(strip=True)
    data1.append({"heading": key})

fields = soup.find_all("div", class_="excerpt subheading post_news")
for field in fields:
    key = field.get_text(strip=True)
    data1.append({"summary": key})

fields = soup.find_all("p")
T = []
for field in fields:
    key = field.get_text(strip=True)
    if len(key) > 40:
        T.append(key)
data1.append({"article": T})
print(data1)

#for 2nd url
data2 = []
url1 = L[1]
driver = webdriver.Chrome()
driver.get(url1)
soup = BeautifulSoup(driver.page_source, "html.parser")

fields = soup.find("h1", class_="artTitle font_faus")
data2.append({"heading": fields.get_text(strip=True)})

fields = soup.find("h2", class_="summary")
data2.append({"summary": fields.get_text(strip=True)})

fields = soup.select("div.artText.medium")
T = []
for field in fields:
    key = field.get_text(strip=True)
    if len(key) > 10:
        T.append(key)
data2.append({"article": T})
print(data2)
driver.quit()

#for 3rd url
data3 = []
url1 = L[2]
driver = webdriver.Chrome()
driver.get(url1)
soup = BeautifulSoup(driver.page_source, "html.parser")

fields = soup.find("h1", class_="heading-three mb-2")
data3.append({"heading": fields.get_text(strip=True)})

fields = soup.find("h2", class_="heading-four font-medium mb-2")
data3.append({"summary": fields.get_text(strip=True)})

fields = soup.select("p")
T = []
count = 0
for field in fields:
    count += 1
    key = field.get_text(strip=True)
    if len(key) > 10:
        if count == 12:
            break
        T.append(key)
data3.append({"article": T})
print(data3)
driver.quit()

data = {L[0]: data1, L[1]: data2, L[2]: data3}

df = pd.DataFrame(data)
df.to_csv("secondary_sources_output_kgp_conflict.csv", index=False, encoding='utf-8-sig')

print("Scraping completed. Data saved to 'secondary_sources_output.csv'")