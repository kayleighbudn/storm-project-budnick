import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect('storm.db')

# RQ1: What event types caused the greatest total property damage across states?
query1 = """
SELECT et.event_type,
    SUM(e.damage_property) AS TOTAL_PROPERTY_DAMAGE
FROM events e
JOIN event_types et ON e.event_type_id = et.event_type_id
GROUP BY et.event_type
ORDER BY TOTAL_PROPERTY_DAMAGE DESC
LIMIT 10
"""

damage_by_type = pd.read_sql(
    query1,
    conn
)

## Print results to make sure query worked
print(damage_by_type)

## Format copy of the table
damage_by_type_table = damage_by_type.copy()

damage_by_type_table["TOTAL_PROPERTY_DAMAGE"] = (
    damage_by_type_table["TOTAL_PROPERTY_DAMAGE"]
    .map("${:,.0f}".format)
)

## Save table
damage_by_type_table.to_csv(
    "tables/top_event_type_damage.csv",
    index=False
)

## Create figure
plt.figure(figsize=(10, 6))

plt.bar(
    damage_by_type["EVENT_TYPE"],
    damage_by_type["TOTAL_PROPERTY_DAMAGE"],
    color="#E8A0BF",
    edgecolor="#A64D79"
)

plt.xticks(
    rotation=45,
    ha="right"
)

plt.title(
    "Top 10 Event Types by Total Property Damage (2015-2020)"
)

plt.xlabel("Event Type")
plt.ylabel("Total Property Damage ($)")

# Format y-axis as currency
ax = plt.gca()
ax.get_yaxis().set_major_formatter(
    plt.matplotlib.ticker.StrMethodFormatter("${x:,.0f}")
)

plt.tight_layout()

plt.savefig(
    "figures/top_event_type_damage.png"
)

plt.close()






# RQ2: Which event types cause the greatest average property damage per event?
query2 = """
SELECT et.event_type,
    AVG(e.damage_property) AS AVG_PROPERTY_DAMAGE
FROM events e
JOIN event_types et ON e.event_type_id = et.event_type_id
GROUP BY et.event_type
HAVING COUNT(*) > 10 
ORDER BY AVG_PROPERTY_DAMAGE DESC
LIMIT 10
"""

avg_damage_by_type = pd.read_sql(
    query2,
    conn
)

print(avg_damage_by_type)

# Format copy of the table
avg_damage_by_type_table = avg_damage_by_type.copy()

# Convert damage values to currency
avg_damage_by_type_table["AVG_PROPERTY_DAMAGE"] = (
    avg_damage_by_type_table["AVG_PROPERTY_DAMAGE"]
    .map("${:,.0f}".format)
)

# Save table
avg_damage_by_type_table.to_csv(
    "tables/top_event_type_avg_damage.csv",
    index=False
)

# Create figure
plt.figure(figsize=(10, 6))

plt.bar(
    avg_damage_by_type["EVENT_TYPE"],
    avg_damage_by_type["AVG_PROPERTY_DAMAGE"],
    color="#E8A0BF",
    edgecolor="#A64D79"
)

plt.xticks(
    rotation=45,
    ha="right"
)

plt.title(
    "Top 10 Event Types by Average Property Damage per Event (2015-2020)"
)

plt.xlabel("Event Type")
plt.ylabel("Average Property Damage ($)")

ax = plt.gca()

ax.get_yaxis().set_major_formatter(
    plt.matplotlib.ticker.StrMethodFormatter("${x:,.0f}")
)

plt.tight_layout()


plt.savefig(
    "figures/avg_damage_by_event_type.png"
)

plt.close()




## Checking if a large hurricane event is skewing the average property damage results
hurricanes_check = pd.read_sql(
    """
    SELECT damage_property
    FROM events e
    JOIN event_types et
    ON e.event_type_id = et.event_type_id
    WHERE et.event_type = 'Hurricane (Typhoon)'
    """,
    conn
)

print("Mean:", hurricanes_check["damage_property"].mean())
print("Median:", hurricanes_check["damage_property"].median())
print("Max:", hurricanes_check["damage_property"].max())

## Median was much lower than the mean, so identifying which events might be skewing the average
hurricane_top_events = pd.read_sql(
    """
    SELECT event_id,
           year,
           state,
           damage_property
    FROM events e
    JOIN event_types et
    ON e.event_type_id = et.event_type_id
    WHERE et.event_type = 'Hurricane (Typhoon)'
    ORDER BY damage_property DESC
    LIMIT 20
    """,
    conn
)

print(hurricane_top_events)

hurricane_top_events.to_csv(
    "tables/top_hurricane_events.csv",
    index=False
)

## Check how much the top 10 events accounts for in total hurricane damage
hurricane_share = pd.read_sql(
    """
    SELECT damage_property
    FROM events e
    JOIN event_types et
    ON e.event_type_id = et.event_type_id
    WHERE et.event_type = 'Hurricane (Typhoon)'
    ORDER BY damage_property DESC
    """,
    conn
)

total_damage = hurricane_share["damage_property"].sum()

top10_damage = (
    hurricane_share.head(10)["damage_property"]
    .sum()
)

share = top10_damage / total_damage

print(share)


## Count of total hurricane events
hurricane_count = pd.read_sql(
    """
    SELECT COUNT(*) AS num_hurricanes
    FROM events e
    JOIN event_types et
    ON e.event_type_id = et.event_type_id
    WHERE et.event_type = 'Hurricane (Typhoon)';
    """,
    conn
)

print(hurricane_count)

## Count of total flash floods

flood_count = pd.read_sql(
    """
    SELECT COUNT(*) AS num_flash_floods
    FROM events e
    JOIN event_types et
    ON e.event_type_id = et.event_type_id
    WHERE et.event_type = 'Flash Flood';
    """,
    conn
)

print(flood_count)

## Creating histogram of hurricane average
plt.figure(figsize=(10,6))

plt.hist(
    hurricanes_check["damage_property"],
    bins=30,
    color = "#E8A0BF",
    edgecolor="#A64D79"
)

plt.title(
    "Distribution of Hurricane Property Damage (2015-2020)"
)

plt.xlabel("Property Damage ($, log scale)")
plt.ylabel("Number of Events")

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.4
)

### Log values because the top values are so extreme
plt.xscale("log")

### Add lines for median and mean
plt.axvline(
    hurricanes_check["damage_property"].median(),
    color="#7A4E6D",
    linestyle="--",
    linewidth=2,
    label=f"Median (${hurricanes_check['damage_property'].median():,.0f})"
)

plt.axvline(
    hurricanes_check["damage_property"].mean(),
    color="#C08081",
    linestyle="--",
    linewidth=2,
    label=f"Mean (${hurricanes_check['damage_property'].mean():,.0f})"
)

plt.legend(
    frameon=True,
    fancybox=True,
    facecolor="#FFF8FB"
)

plt.tight_layout()

plt.savefig(
    "figures/hurricane_damage_distribution.png"
)

plt.close()

## Creating table of stats for hurricanes and floods

flash_flood_stats = pd.read_sql(
    """
    SELECT COUNT(*) AS num_events,
           AVG(damage_property) AS avg_damage,
           SUM(damage_property) AS total_damage
    FROM events e
    JOIN event_types et
    ON e.event_type_id = et.event_type_id
    WHERE et.event_type = 'Flash Flood'
    """,
    conn
)

hurricane_stats = pd.read_sql(
    """
    SELECT COUNT(*) AS num_events,
           AVG(damage_property) AS avg_damage,
           SUM(damage_property) AS total_damage
    FROM events e
    JOIN event_types et
    ON e.event_type_id = et.event_type_id
    WHERE et.event_type = 'Hurricane (Typhoon)'
    """,
    conn
)

## Creating table to compare hurricanes and floods
comparison = pd.DataFrame(
    {
        "Event Type": [
            "Flash Flood",
            "Hurricane (Typhoon)"
        ],
        "Number of Events": [
            flash_flood_stats.iloc[0]["num_events"],
            hurricane_stats.iloc[0]["num_events"]
        ],
        "Average Damage": [
            flash_flood_stats.iloc[0]["avg_damage"],
            hurricane_stats.iloc[0]["avg_damage"]
        ],
        "Total Damage": [
            flash_flood_stats.iloc[0]["total_damage"],
            hurricane_stats.iloc[0]["total_damage"]
        ]
    }
)

comparison_table = comparison.copy()

comparison_table["Average Damage"] = (
    comparison_table["Average Damage"]
    .map("${:,.0f}".format)
)

comparison_table["Total Damage"] = (
    comparison_table["Total Damage"]
    .map("${:,.0f}".format)
)

comparison_table["Number of Events"] = (
    comparison_table["Number of Events"]
    .map("{:,}".format)
)

comparison_table.to_csv(
    "tables/flash_flood_vs_hurricane.csv",
    index=False
)

## Create figure for comparison
fig, axs = plt.subplots(
    1, 3,
    figsize=(14, 5)
)

# Number of Events
axs[0].bar(
    comparison["Event Type"],
    comparison["Number of Events"],
    color = "#E8A0BF",
    edgecolor="#A64D79"
)

axs[0].set_title(
    "Number of Events"
)

### Average damage
axs[1].bar(
    comparison["Event Type"],
    comparison["Average Damage"]/1_000_000,
    color="#E8A0BF",
    edgecolor="#A64D79"
)

axs[1].set_title(
    "Average Damage per Event ($ Millions)"
)

axs[1].yaxis.set_major_formatter(
    plt.matplotlib.ticker.StrMethodFormatter("${x:,.0f}")
)

### Total damage
axs[2].bar(
    comparison["Event Type"],
    comparison["Total Damage"]/1_000_000_000,
    color="#E8A0BF",
    edgecolor="#A64D79"
)

axs[2].set_title(
    "Total Property Damage ($ Billions)"
)

axs[2].yaxis.set_major_formatter(
    plt.matplotlib.ticker.StrMethodFormatter("${x:,.0f}")
)

fig.suptitle(
    "Flash Flood vs Hurricane Damage Comparison (2015-2020)",
    fontsize=14
)

plt.tight_layout()

plt.savefig(
    "figures/flash_flood_vs_hurricane_comparison.png"
)

plt.close()

conn.close()