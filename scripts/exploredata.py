import pandas as pd

# looking at details file
details = pd.read_csv("data/raw/StormEvents_details-ftp_v1.0_d2015_c20260323.csv")
print(details.columns.tolist())

# looking at fatalities file
fatalities = pd.read_csv("data/raw/StormEvents_fatalities-ftp_v1.0_d2015_c20260323.csv")
print(fatalities.columns.tolist())

# looking at locations file
locations = pd.read_csv("data/raw/StormEvents_locations-ftp_v1.0_d2016_c20260707.csv")
print(locations.columns.tolist())

print(details["EVENT_ID"].nunique())
print(len(details))

print(details["EPISODE_ID"].nunique())
print(len(details))

# One episode can have multiple events, but each event has a unique identifier. So we can use EVENT_ID to join the three files together.
# EVENT_ID is unique identifier

print("Fatalities rows:", len(fatalities))
print("Fatalities unique EVENT_ID:", fatalities["EVENT_ID"].nunique())

print("Locations rows:", len(locations))
print("Locations unique EVENT_ID:", locations["EVENT_ID"].nunique())

# Some events have multiple fatalities records

# Many events have multiple locations records, but each location record has a unique identifier. So we can use LOCATION_ID to join the locations file with the other two files.

print(
    details["EVENT_TYPE"].nunique()
)

print(
    sorted(
        details["EVENT_TYPE"].unique()
    )[:20]
)

