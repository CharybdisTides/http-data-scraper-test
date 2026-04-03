
import pandas as pd
import requests
from bs4 import BeautifulSoup

url = "https://fitaudit.com/categories/ssn/vitamin_a"
r = requests.get(url)

soup = BeautifulSoup(r.text, "html.parser")

# data = {"URL": {}, "Value": {}, "Unit": {}}

# rows = soup.select(".table-item.nutrient_tbl__active")


# for r in rows:
#     name_tag = r.select_one(".tbl-name a")
#     #value_tag = r.select_one(".tbl-value")
#     unit_tag = r.select_one(".tbl-unit")

#     name = name_tag.text.strip().lower().replace(" ", "_")
#     print("name")
#     data["URL"][name] = name_tag["href"]
#     #data["Value"][name] = value_tag.text.strip()
#    # data["Unit"][name] = unit_tag.text.strip()
sub_url = "https://fitaudit.com/food/193576" #name_tag["href"]
print(sub_url)
r = requests.get(url)
soup = BeautifulSoup(r.text, "html.parser")
print(soup.find(id="bju_tbl.tbl pr__tbrick"))


# table = soup.select_one("#bju_tbl")

# for sub_row in table.select("tbody tr"):
#     name = sub_row.select_one(".tbl-name").text.strip()
#     value = sub_row.select_one(".tbl-value").text.strip()
#     unit = sub_row.select_one(".tbl-unit").text.strip()

#     print(name, value, unit)

#print(data)

# ####### Puting into pandas data table
# df = pd.DataFrame({
#     "url": data["URL"],
#     "value": data["Value"]
# })

# df = df.reset_index().rename(columns={"index": "item"})

###### Turning into CSV

#df.to_csv('output_file.csv')
