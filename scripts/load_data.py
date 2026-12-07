import pandas as pd
import sqlite3

conn = sqlite3.connect("storm.db")

details = pd.read_csv(
    "data/raw/StormEvents_details-ftp_v1.0_d2015_c20260323.csv"
)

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

event_types.to_sql(
    "event_types",
    conn,
    if_exists="append",
    index=False
)