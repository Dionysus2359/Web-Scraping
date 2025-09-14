import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import pandas as pd
from selenium import webdriver

baseurl = "https://www.landconflictwatch.org/conflicts/handri-neeva-sujala-water-canal-project#"

response = requests.get(baseurl)
soup = BeautifulSoup(response.text, "html.parser")

L = []

seen = set()
fields = soup.find("div", class_="conflicts_summary w-richtext")
links = fields.find_all("a", href = True )
for link in links:
    href = link.get("href")
    full_url = urljoin(baseurl, href)
    if full_url not in seen:
        seen.add(full_url)
        L.append(full_url)

# for first url
data1 = []
url1 = L[0]
response = requests.get(url1)
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")

fields = soup.find("h1", class_="art-sec-ttl literatafont")
key = fields.get_text(strip=True)
data1.append({"heading": key})

fields = soup.find("span", class_="less-cont")
key = fields.get_text(strip=True)
data1.append({"summary": key})

fields = soup.find_all("p")
T = []
for field in fields:
    key = field.get_text(strip=True)
    if len(key) > 40:
        T.append(key)
data1.append({"article": T})
print(data1)

# for 2nd
data2 = []
url1 = L[1]
response = requests.get(url1)
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")

fields = soup.find("h1")
key = fields.get_text(strip=True)
data2.append({"heading": key})

fields = soup.find("h2", class_="desc_data")
key = fields.get_text(strip=True)
data2.append({"summary": key})

fields = soup.find_all("p")
T = []
for field in fields:
    key = field.get_text(strip=True)
    if len(key) > 40:
        T.append(key)
data2.append({"article": T})
print(data2)

data3 = []
url1 = L[2]
response = requests.get(url1)
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")

fields = soup.find("h1", class_="title")
key = fields.get_text(strip=True)
data3.append({"heading": key})

fields = soup.find("h2", class_="sub-title")
key = fields.get_text(strip=True)
data3.append({"summary": key})

fields = soup.find_all("p")
T = []
for field in fields:
    key = field.get_text(strip=True)
    if len(key) > 40:
        T.append(key)
data3.append({"article": T})
print(data3)

data4 = []
url1 = L[3]
response = requests.get(url1)
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")

fields = soup.find("h1", class_="title")
key = fields.get_text(strip=True)
data4.append({"heading": key})

fields = soup.find("h2", class_="sub-title")
key = fields.get_text(strip=True)
data4.append({"summary": key})

fields = soup.find_all("p")
T = []
for field in fields:
    key = field.get_text(strip=True)
    if len(key) > 40:
        T.append(key)
data4.append({"article": T})
print(data4)

data5 = []
url1 = L[4]
response = requests.get(url1)
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")

fields = soup.find("h1", class_="arr--story--headline-h1 story-headline-m_headline__x10-O story-headline-m_dark__1_kPz")
key = fields.get_text(strip=True)
data5.append({"heading": key})

fields = soup.select_one("div.p-alt.arr--sub-headline.arrow-component.subheadline-m_subheadline__3fd7z.subheadline-m_dark__28u00")
key = fields.get_text(strip=True)
data5.append({"summary": key})

fields = soup.find_all("p")
T = []
for field in fields:
    key = field.get_text(strip=True)
    if len(key) > 40:
        T.append(key)
data5.append({"article": T})
print(data5)

data6 = []
url1 = L[5]
response = requests.get(url1)
response.encoding = "utf-8"
soup = BeautifulSoup(response.text, "html.parser")

fields = soup.find("h1", class_="arr--story--headline-h1 story-headline-m_headline__x10-O story-headline-m_dark__1_kPz")
key = fields.get_text(strip=True)
data6.append({"heading": key})

fields = soup.select_one("div.p-alt.arr--sub-headline.arrow-component.subheadline-m_subheadline__3fd7z.subheadline-m_dark__28u00")
key = fields.get_text(strip=True)
data6.append({"summary": key})

fields = soup.find_all("p")
T = []
for field in fields:
    key = field.get_text(strip=True)
    if len(key) > 40:
        T.append(key)
data6.append({"article": T})
print(data6)


data = {L[0]: data1, L[1]: data2, L[2]: data3 , L[3]: data4, L[4]: data5, L[5]: data6}

df = pd.DataFrame(data)
df.to_csv("secondary_sources_output_farmers_unhappy.csv", index=False, encoding='utf-8-sig')

print("Scraping completed. Data saved to 'secondary_sources_output_farmers_unhappy.csv'")