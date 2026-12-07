import pandas as pd
import sqlite3

conn = sqlite3.connect("storm.db")

details = pd.read_csv(
    "data/raw/StormEvents_details-ftp_v1.0_d2015_c20260323.csv"
)

# Loading event types
event_types = pd.DataFrame(
    sorted(details["EVENT_TYPE"].unique()),
    columns=["EVENT_TYPE"]
)

event_types["EVENT_TYPE_ID"] = (
    event_types.index + 1
)

event_types = event_types[
    ["EVENT_TYPE_ID", "EVENT_TYPE"]
]

print(event_types.head())

# Saving event types to database
event_types.to_sql(
    "event_types",
    conn,
    if_exists="replace",
    index=False
)

# Creating episodes table
episodes = details[
    ["EPISODE_ID", "EPISODE_NARRATIVE"]
].drop_duplicates()

print(episodes.head())
print(len(episodes))

episodes.columns = [
    "episode_id",
    "episode_narrative"
]

episodes.to_sql(
    "episodes",
    conn,
    if_exists="replace",
    index=False
)

# Dictionary for event type lookup
event_type_lookup = dict(
    zip(
        event_types["EVENT_TYPE"],
        event_types["EVENT_TYPE_ID"]
    )
)

print(event_type_lookup["Hail"])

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
    if_exists="replace",
    index=False
)

# Building dataframe for fatalities

fatalities = pd.read_csv(
    "data/raw/StormEvents_fatalities-ftp_v1.0_d2015_c20260323.csv"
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
    if_exists="replace",
    index=False
)
