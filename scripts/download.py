
import re
import os

years = range(2015, 2021)

url = 'https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/'

raw_dir = "data/raw"
os.makedirs(raw_dir, exist_ok=True)

os.system(f'curl -s "{url}" > directory.html')

with open("directory.html", "r") as f:
    html = f.read(
    )

print(html[:500])