import pandas as pd

# looking at details file
df1 = pd.read_csv("data/raw/StormEvents_details-ftp_v1.0_d2015_c20260323.csv")
print(df1.columns.tolist())

# looking at fatalities file
df2 = pd.read_csv("data/raw/StormEvents_fatalities-ftp_v1.0_d2015_c20260323.csv")
print(df2.columns.tolist())

# looking at locations file
df3 = pd.read_csv("data/raw/StormEvents_locations-ftp_v1.0_d2016_c20260707.csv")
print(df3.columns.tolist())