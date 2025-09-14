import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://www.landconflictwatch.org/conflicts/handri-neeva-sujala-water-canal-project#"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

data = {}

fields = soup.find_all("div", class_="conflict_stats-sub", limit= 4)
values = soup.find_all("div", class_="conflict_stats", limit= 4)
for field, value in zip(fields, values):
    key = field.get_text(strip=True)
    val = value.get_text(strip=True)
    data[key] = val

fields = soup.find_all("div", class_="conflict_insights-sub")
values = soup.find_all("div", class_="conflict_insights-name")
for field, value in zip(fields, values):
    key = field.get_text(strip=True)
    val = value.get_text(strip=True)
    data[key] = val
#legal violation
fields = soup.find("p", class_="conflict_body-block-title is-verical")
values = soup.find_all("div", class_="conflict_body-block-text is-meium is-leftt-aligned")
key = fields.get_text(strip=True)
T =[]
for value in values:
    val = value.get_text(strip=True)
    if len(val) > 0:
        T.append(val)
if T != []:
    data[key] = T

fields = soup.find("h4", class_="conflict_body-block-title")
values = soup.find_all("p", class_="conflict_body-block-text text-left-aligned", limit= 3)
key = fields.get_text(strip=True)
T = []
for value in values:
    val = value.get_text(strip=True)
    if len(val) > 0:
        T.append(val)
data[key] = T

fields = soup.find_all("h4", class_="conflict_body-block-title")
key = fields[3].get_text(strip=True)
T = []
values = soup.find_all("p", class_="conflitct_tag", limit= 3)
for value in values[1:]:
    val = value.get_text(strip=True)
    if len(val) > 0:
        T.append(val)
data[key] = T
# nFields = fields[2:]
# values = soup.find_all("p", class_="conflitct_tag")
# for field, value in zip(nFields, values):
#     if field.get_text(strip=True) == "Type of Land":
#         key = field.get_text(strip=True)
#         val = value.get_text(strip=True)
#         data[key] = val
# fields = soup.find_all("h4", class_="conflict_body-block-title")
# nFields = fields[2:]
# values = soup.find_all("p", class_="conflitct_tag")
# for field, value in zip(nFields, values):
#     if field.get_text(strip=True) == "Type of Land":
#         key = field.get_text(strip=True)
#         val = value.get_text(strip=True)
#         data[key] = val

for field in soup.find_all("p", class_="conflict_body-block-title"):
    label = field.get_text(strip=True)
    if label == "Total investment involved (in Crores):":
        value = field.find_next("p", class_="paragraph inline")
        if value:
            val = value.find_next("p", class_="paragraph inline")
            if val:
                data[label] = val.get_text(strip=True)
                break
summary = ' '.join(soup.find("meta", {"property": "og:description"})["content"].split()[:20])
print("Extracted Data:")
print("Summary (20 words max):", ' '.join(soup.find("meta", {"property": "og:description"})["content"].split()[:20]), "...")
print("Start Date:", data.get("Year started", "Not found"))
print("Land Area Affected(ha.):", data.get("Land area affected", "Not found"))
print("Sector:", data.get("Sector", "Not found"))
print("Reason or Cause of Conflict:", data.get("Reason/Cause of conflict", "Not found"))
print("Legal violation (if any):", data.get("Legislations/Policies Involved", "Not found"))
print("Demand/Contention of the Affected Community:", data.get("Demand/Contention of the Affected Community", "Not found"))
print("Type of Land:", data.get("Type of Land", "Not found"))
print("Total Investment (if any) in Rs(crore):", data.get("Total investment involved (in Crores):", "Not found"))

structured_data = {
    "Summary (20 words max):": ' '.join(soup.find("meta", {"property": "og:description"})["content"].split()[:20]),
    "Start Date:": data.get("Year started", "Not found"),
    "Land Area Affected(ha.):": data.get("Land area affected", "Not found"),
    "Sector:": data.get("Sector", "Not found"),
    "Reason or Cause of Conflict:": data.get("Reason/Cause of conflict", "Not found"),
    "Legal violation (if any):": data.get("Legislations/Policies Involved", "Not found"),
    "Demand/Contention of the Affected Community:": data.get("Demand/Contention of the Affected Community", "Not found"),
    "Type of Land:": data.get("Type of Land", "Not found"),
    "Total Investment (if any) in Rs(crore):": data.get("Total investment involved (in Crores):", "Not found")
}

df = pd.DataFrame([structured_data])
df.to_csv("farmers_unhappy_withCompensation_data.csv", index=False)