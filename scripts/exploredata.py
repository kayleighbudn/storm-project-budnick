import pandas as pd

# looking at details file
df1 = pd.read_csv("/Users/kayleighbudnick/Documents/storm-project-budnick/data/raw/StormEvents_details-ftp_v1.0_d2015_c20260323.csv")

print(df1.head(5))
print(df1.columns.tolist())

