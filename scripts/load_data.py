import pandas as pd
import sqlite3
import os

conn = sqlite3.connect("storm.db")

files = os.listdir("data/raw")
years = range(2015, 2021)

all_event_types = set()

## EVENT TYPE LOOKUP TABLE CREATION 

for year in years:

    details_file = next(
        f for f in files
        if f.startswith("StormEvents_details")
        and f"_d{year}_" in f
        and f.endswith(".csv")
    )

    details = pd.read_csv(
        f"data/raw/{details_file}"
    )

    all_event_types.update(
        details["EVENT_TYPE"].unique()
    )

event_types = pd.DataFrame(
    sorted(all_event_types),
    columns=["EVENT_TYPE"]
)

event_types["EVENT_TYPE_ID"] = (
    event_types.index + 1
)

event_types = event_types[
    ["EVENT_TYPE_ID", "EVENT_TYPE"]
]

event_types.to_sql(
    "event_types",
    conn,
    if_exists="replace",
    index=False
)

event_type_lookup = dict(
    zip(
        event_types["EVENT_TYPE"],
        event_types["EVENT_TYPE_ID"]
    )
)

for year in years:

    ## LOADING ALL YEAR FILES

    print(f"Loading {year}")

    details_file = next(
        f for f in files
        if f.startswith("StormEvents_details")
        and f"_d{year}_" in f
        and f.endswith(".csv")
    )

    fatalities_file = next(
        f for f in files
        if f.startswith("StormEvents_fatalities")
        and f"_d{year}_" in f
        and f.endswith(".csv")
    )

    locations_file = next(
        f for f in files
        if f.startswith("StormEvents_locations")
        and f"_d{year}_" in f
        and f.endswith(".csv")
    )

    details = pd.read_csv(
        f"data/raw/{details_file}"
    )

    fatalities = pd.read_csv(
        f"data/raw/{fatalities_file}"
    )

    locations = pd.read_csv(
        f"data/raw/{locations_file}"
    )

    ## EPISODES

    # Building episodes dataframe
        episodes = details[
            ["EPISODE_ID", "EPISODE_NARRATIVE"]
        ].drop_duplicates()

        episodes.columns = [
            "episode_id",
            "episode_narrative"
        ]

        episodes.to_sql(
            "episodes",
            conn,
            if_exists="append",
            index=False
        )

    ## EVENTS

    # Building events dataframe
    events = details.copy()

    events["EVENT_TYPE_ID"] = (
        events["EVENT_TYPE"]
            .map(event_type_lookup)
    )

    events = events[
        [
            "EVENT_ID",
            "EPISODE_ID",
            "EVENT_TYPE_ID",
            "STATE",
            "STATE_FIPS",
            "YEAR",
            "MONTH_NAME",
            "BEGIN_DATE_TIME",
            "END_DATE_TIME",
            "INJURIES_DIRECT",
            "INJURIES_INDIRECT",
            "DEATHS_DIRECT",
            "DEATHS_INDIRECT",
            "DAMAGE_PROPERTY",
            "DAMAGE_CROPS",
            "MAGNITUDE",
            "MAGNITUDE_TYPE",
            "EVENT_NARRATIVE"
        ]
    ]

    # Renaming columns to match database schema
    events.columns = [
        "event_id",
        "episode_id",
        "event_type_id",
        "state",
        "state_fips",
        "year",
        "month_name",
        "begin_date_time",
        "end_date_time",
        "injuries_direct",
        "injuries_indirect",
        "deaths_direct",
        "deaths_indirect",
        "damage_property",
        "damage_crops",
        "magnitude",
        "magnitude_type",
        "event_narrative"
    ]

    # Verifying the events table
    print(events.head())
    print(events.columns.tolist())

    print(events["event_type_id"].isna().sum())

    # Saving events table to database
    events.to_sql(
        "events",
        conn,
        if_exists="append",
        index=False
    )

    ## FATALITIES

    # Building dataframe for fatalities

    fatalities = pd.read_csv(
        f"data/raw/{fatalities_file}"
    )

    fatalities = fatalities[
        [
            "FATALITY_ID",
            "EVENT_ID",
            "FATALITY_TYPE",
            "FATALITY_DATE",
            "FATALITY_AGE",
            "FATALITY_SEX",
            "FATALITY_LOCATION"
        ]
    ]

    # Renaming columns to match database schema
    fatalities.columns = [
        "fatality_id",
        "event_id",
        "fatality_type",
        "fatality_date",
        "fatality_age",
        "fatality_sex",
        "fatality_location"
    ]

    # Verifying the fatalities table

    print(fatalities.head())
    print(fatalities.columns.tolist())

    # Saving fatalities table to database
    fatalities.to_sql(
        "fatalities",
        conn,
        if_exists="append",
        index=False
    )


    ## LOCATIONS

    # Building dataframe for locations
    locations = pd.read_csv(
        f"data/raw/{locations_file}"
    )

    locations = locations[
        [
            "EVENT_ID",
            "LOCATION_INDEX",
            "LOCATION",
            "RANGE",
            "AZIMUTH",
            "LATITUDE",
            "LONGITUDE",
            "LAT2",
            "LON2"
        ]
    ]

    # Renaming columns to match database schema
    locations.columns = [
        "event_id",
        "location_index",
        "location",
        "range",
        "azimuth",
        "latitude",
        "longitude",
        "lat2",
        "lon2"
    ]

    # Checking for duplicate composite keys
    print(
        locations[
            ["event_id", "location_index"]
        ].duplicated().sum()
    )

    # Saving locations table to database
    locations.to_sql(
        "locations",
        conn,
        if_exists="append",
        index=False
    )
