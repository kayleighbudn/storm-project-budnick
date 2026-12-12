import pandas as pd
import os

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

# Cleaning checks

print(details.isnull().sum().sort_values(ascending=False))

print(sorted(details["STATE"].unique()))

print(sorted(details["CZ_TIMEZONE"].dropna().unique()))

print(details["EVENT_ID"].duplicated().sum())

print(fatalities["FATALITY_ID"].duplicated().sum())


print("\nFatalities missing values:")
print(
    fatalities.isnull()
    .sum()
    .sort_values(ascending=False)
)

print("\nLocations missing values:")
print(
    locations.isnull()
    .sum()
    .sort_values(ascending=False)
)

print("\nFatality sexes:")
print(sorted(fatalities["FATALITY_SEX"].dropna().unique()))

print("\nFatality types:")
print(sorted(fatalities["FATALITY_TYPE"].dropna().unique()))

print("\nSample locations:")
print(sorted(locations["LOCATION"].dropna().unique())[:50])

fatalities["FATALITY_TYPE"].unique()

fatalities["FATALITY_TYPE"].str.strip().unique()

locations["LOCATION_CLEAN"] = (
    locations["LOCATION"]
    .str.strip()
)

print(
    len(locations["LOCATION"].unique())
)

print(
    len(locations["LOCATION_CLEAN"].unique())
)


print(locations["LOCATION"].str.upper().nunique())

print(locations["LOCATION"].nunique())

print(
    locations["LOCATION"]
    .str.strip()
    .duplicated()
    .sum()
)

all_episodes = []

for year in range(2015, 2021):

    details_file = next(
        f for f in os.listdir("data/raw")
        if f.startswith("StormEvents_details")
        and f"_d{year}_" in f
        and f.endswith(".csv")
    )

    details = pd.read_csv(
        f"data/raw/{details_file}"
    )

    all_episodes.append(
        details[
            ["EPISODE_ID", "EPISODE_NARRATIVE"]
        ]
    )

episodes = pd.concat(all_episodes)

print(
    episodes.groupby("EPISODE_ID")["EPISODE_NARRATIVE"]
    .nunique()
    .sort_values(ascending=False)
    .head(20)
)

print(
    episodes[
        episodes["EPISODE_ID"] == 112919
    ][["EPISODE_ID", "EPISODE_NARRATIVE"]]
)

problem_ids = (
    episodes.groupby("EPISODE_ID")["EPISODE_NARRATIVE"]
    .nunique()
)

print(problem_ids[problem_ids > 1])
print(len(problem_ids[problem_ids > 1]))


print(episodes[
    episodes["EPISODE_ID"] == 112919
    ]["EPISODE_NARRATIVE"].unique()
)