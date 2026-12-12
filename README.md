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

### Data Cleaning

These data cleaning steps are performed in `load_data.py`:

- Convert DAMAGE_PROPERTY and DAMAGE_CROPS values to numeric dollar amounts
- Treat missing damage values as 0
- Convert BEGIN_DATE_TIME and END_DATE_TIME to datetime values
- Standardize timezone values to UTC offsets
- Retain valid NOAA reporting regions which includes major bodies of water and US territories
- Check for duplicate primary keys
- Remove duplicate episode records across years
- Strip whitespace from text fields

### Requirements:
Install dependencies with:

`pip install -r requirements.txt`

## Commands

### 1. Download NOAA data
    
    python scripts/download.py

### 2. Unzip downloaded files

    gunzip -k data/raw/*.gz

### 3. Create the database schema

    sqlite3 storm.db < schema.sql

### 4. Load and clean data
    
    python scripts/load_data.py

### 5. Verify database tables

    sqlite3 storm.db
    .tables

    Expected tables:
        
        - episodes
        - event_types
        - events
        - fatalities
        - locations




