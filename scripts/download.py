
import re
import os

# Setting time range 
years = range(2015, 2021)

url = 'https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/'

# Made a place to store the raw data
raw_dir = "data/raw"
os.makedirs(raw_dir, exist_ok=True)

# Downloaded the NOAA data
os.system(f'curl -s "{url}" > directory.html')

with open("directory.html", "r") as f:
    html = f.read(
    )

with open("data/download_log.txt", "w") as log:
    log.write("Downloaded files:\n")

# Checking for the details files for specific years, in loop so not to be hard-coded
for year in years:

    pattern = rf"StormEvents_details-ftp_v1\.0_d{year}_c[0-9]+\.csv\.gz"
    match = re.search(pattern, html)
    if match:
        print(f"Found details file for year {year}: {match.group()}")
        filename = match.group()
        new_url = url + filename
        os.system(f'curl -o {raw_dir}/{filename} "{new_url}"')
        with open("data/download_log.txt", "a") as log:
            log.write(filename + "\n")
    else:
        raise ValueError(f"No details file found for {year}")

# Checking for the fatalities files for specific years, in loop so not to be hard-coded
for year in years:

    pattern = rf"StormEvents_fatalities-ftp_v1\.0_d{year}_c[0-9]+\.csv\.gz"
    match = re.search(pattern, html)
    if match:
        print(f"Found fatalities file for year {year}: {match.group()}")
        filename = match.group()
        new_url = url + filename
        os.system(f'curl -o {raw_dir}/{filename} "{new_url}"')
        with open("data/download_log.txt", "a") as log:
            log.write(filename + "\n")
    else:
            raise ValueError(f"No fatalities file found for {year}")

# Checking for the locations files for specific years, in loop so not to be hard-coded
for year in years:

    pattern = rf"StormEvents_locations-ftp_v1\.0_d{year}_c[0-9]+\.csv\.gz"
    match = re.search(pattern, html)
    if match:
        print(f"Found locationsfile for year {year}: {match.group()}")
        filename = match.group()
        new_url = url + filename
        os.system(f'curl -o {raw_dir}/{filename} "{new_url}"')
        with open("data/download_log.txt", "a") as log:
            log.write(filename + "\n")
    else:
            raise ValueError(f"No locations file found for {year}")

os.system("gunzip -kf data/raw/*.gz")

print("\nDownload and decompression complete.")
