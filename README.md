# NOAA Storm Events Project - STAT3205

### Status: 

- Data downloaded
- Database schema created
- Data loaded into SQLite database
- ERD complete

### Years: 2015-2020

### Repository Structure:
- scripts/
- data/
- figures/
- tables/
- report/
- schema.sql
- queries.sql

### Database Design
The database has 5 tables:
- episodes
- event_types
- events
- fatalities
- locations

The ERD is available in report/ERD_Storm_Data.png

### Requirements:
Install dependencies with:

`pip install -r requirements.txt`

## Commands

### 1. Download NOAA data
    
    python scripts/download.py

### 2. Unzip downloaded files

    `gunzip -k data/raw/*.gz`

### 3. Create the database schema

    `sqlite3 storm.db < schema.sql`

### 4. Load all 2015-2020 data
    
    python scripts/load_data.py




