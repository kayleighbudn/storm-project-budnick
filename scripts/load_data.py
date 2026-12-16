import pandas as pd
import sqlite3
import os

# Cleaning function for damage values to dollars
# Treats missing values as $0 in damage
def convert_damage(value):
    if pd.isna(value):
        return 0
    value = str(value).strip()

    if value.endswith("K"):
        return float(value[:-1]) * 1000
    if value.endswith("M"):
        return float(value[:-1]) * 1000000
    if value.endswith("B"):
        return float(value[:-1]) * 1000000000
    if value == "":
        return 0
    return float(value)

# Converting timezone strings to the UTC offset 
timezone_map = {
    "EST-5": -5,
    "CST-6": -6,
    "MST-7": -7,
    "PST-8": -8,
    "AKST-9": -9,
    "HST-10": -10,
    "SST-11": -11,
    "AST-4": -4,
    "GST10": 10
}

# Connecting to SQLite database
conn = sqlite3.connect("storm.db")

# Listing all raw data files and defining range of years for analysis
files = os.listdir("data/raw")
years = range(2015, 2021)

# Collecting unique event types and episode records across all years
all_event_types = set()
all_episodes = []

# Setting up for the event-type lookup table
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
    
    all_episodes.append(
        details[
            ["EPISODE_ID", "EPISODE_NARRATIVE"]
        ]
    )

# Concatenating all episode data into one dataframe
episodes = pd.concat(all_episodes)

# Some episode IDs appear multiple times with minor formatting differences in the narrative text
# I keep one record per EPISODE_ID
episodes = episodes.drop_duplicates(
    subset=["EPISODE_ID"]
)
 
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

# Creating the event-type lookup table
event_types = pd.DataFrame(
    sorted(all_event_types),
    columns=["EVENT_TYPE"]
)

# Assigning unique IDs to each event type
event_types["EVENT_TYPE_ID"] = (
    event_types.index + 1
)

# Reordering columns 
event_types = event_types[
    ["EVENT_TYPE_ID", "EVENT_TYPE"]
]

# Saving event-type lookup table to the SQL database
event_types.to_sql(
    "event_types",
    conn,
    if_exists="append",
    index=False
)

# Creating a dictionary for looking up event type IDs
event_type_lookup = dict(
    zip(
        event_types["EVENT_TYPE"],
        event_types["EVENT_TYPE_ID"]
    )
)

# Loop for processing each year's data files
for year in years:

    ## Loading all year files and preparing dataframes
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

    ## DETAILS

    # Reading the details CSV file
    details = pd.read_csv(
        f"data/raw/{details_file}"
    )

    # Converting damage values to dollars for consistency
    details["DAMAGE_PROPERTY"] = (
        details["DAMAGE_PROPERTY"].apply(convert_damage)
    )

    details["DAMAGE_CROPS"] = (
        details["DAMAGE_CROPS"].apply(convert_damage)
    )

    # Making sure no negative damage values exist after conversion
    assert (
        details["DAMAGE_PROPERTY"] >= 0
    ).all(), "Negative property damage found."

    assert (
        details["DAMAGE_CROPS"] >= 0
    ).all(), "Negative crop damage found."

    # Converting text dates into datetime objects
    details["BEGIN_DATE_TIME"] = pd.to_datetime(
        details["BEGIN_DATE_TIME"],
        format="%d-%b-%y %H:%M:%S",
        errors="coerce"
    )

    details["END_DATE_TIME"] = pd.to_datetime(
        details["END_DATE_TIME"],
        format="%d-%b-%y %H:%M:%S",
        errors="coerce"
        )

    # Checking for invalid dates
    assert details["BEGIN_DATE_TIME"].notna().all(), \
    f"Missing or invalid beginning dates in {year}."

    assert details["END_DATE_TIME"].notna().all(), \
    f"Missing or invalid ending dates in {year}."

    # Making sure no events end before they begin
    assert (
        details["END_DATE_TIME"] 
        >= details["BEGIN_DATE_TIME"]
    ).all(), "Event ends before it begins."

    # Convert timezone strings to the UTC offset
    details["CZ_TIMEZONE"] = (
        details["CZ_TIMEZONE"].map(timezone_map)
    )

    ## EVENTS

    # Building events dataframe
    events = details.copy()

    # Mapping event types to their corresponding IDs
    events["EVENT_TYPE_ID"] = (
        events["EVENT_TYPE"]
            .map(event_type_lookup)
    )

    assert (
        events["EVENT_TYPE_ID"]
        .isna()
        .sum()
        == 0
    ), "Missing event type IDs found."

    # Selecting and ordering relevant columns for the events table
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
            "CZ_TIMEZONE",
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

    # Renaming columns to match database schema for consistency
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
        "cz_timezone",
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

    # Converting damage values to numeric

    events["damage_property"] = pd.to_numeric(
    events["damage_property"]
    )

    events["damage_crops"] = pd.to_numeric(
    events["damage_crops"]
    )

    # Saving the events table to SQL database
    events.to_sql(
        "events",
        conn,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(events)} events for {year}")

    ## FATALITIES

    # Building dataframe for fatalities
    fatalities = pd.read_csv(
        f"data/raw/{fatalities_file}"
    )

    # Stripping whitespace from fatality location and sex columns
    fatalities["FATALITY_LOCATION"] = (
    fatalities["FATALITY_LOCATION"]
    .str.strip()
    )

    fatalities["FATALITY_SEX"] = (
    fatalities["FATALITY_SEX"]
    .str.strip()
    )

    # Selecting and ordering relevant columns for the fatalities table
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

    # Renaming columns to match database schema for consistency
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

    # Saving the fatalities table to SQL database
    fatalities.to_sql(
        "fatalities",
        conn,
        if_exists="append",
        index=False
    )
    
    print(f"Loaded {len(fatalities)} fatalities for {year}")

    ## LOCATIONS

    # Building dataframe for locations
    locations = pd.read_csv(
        f"data/raw/{locations_file}"
    )

    # Stripping whitespace from location column
    locations["LOCATION"] = (
    locations["LOCATION"]
    .str.strip()
    )

    # Selecting and ordering relevant columns for the locations table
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

    # Renaming columns to match database schema for consistency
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

    # Checking for duplicate composite keys in the locations table
    print(
        locations[
            ["event_id", "location_index"]
        ].duplicated().sum()
    )

    # Saving the locations table to SQL database
    locations.to_sql(
        "locations",
        conn,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(locations)} locations for {year}")

# Data validation checks
assert (
    pd.read_sql(
        "SELECT COUNT(*) c FROM events",
        conn
    ).iloc[0,0]
    ==
    pd.read_sql(
        "SELECT COUNT(DISTINCT event_id) c FROM events",
        conn
    ).iloc[0,0]
), "Duplicate event IDs found."

assert (
    pd.read_sql(
        """
        SELECT COUNT(*)
        FROM fatalities f
        LEFT JOIN events e
        ON f.event_id = e.event_id
        WHERE e.event_id IS NULL
        """,
        conn
    ).iloc[0,0]
    == 0
), "Fatalities reference missing events."

assert (
    pd.read_sql(
        """
        SELECT COUNT(*)
        FROM locations l
        LEFT JOIN events e
        ON l.event_id = e.event_id
        WHERE e.event_id IS NULL
        """,
        conn
    ).iloc[0,0]
    == 0
), "Locations reference missing events."

assert (
    pd.read_sql(
        "SELECT COUNT(*) c FROM episodes",
        conn
    ).iloc[0,0]
    ==
    pd.read_sql(
        "SELECT COUNT(DISTINCT episode_id) c FROM episodes",
        conn
    ).iloc[0,0]
), "Duplicate episode IDs found."

# Message to check data load ran properly
print("All validation checks passed. Data load complete!")

conn.close()

