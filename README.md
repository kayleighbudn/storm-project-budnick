# NOAA Storm Events Project - STAT3205

### Status: 

- Data downloaded
- Database schema created
- Data loaded into SQLite database
- ERD complete
- Queries written
- Analysis complete
- Report complete

### Years: 2015-2020

### Repository Structure:

- `scripts/`
- `data/`
- `figures/`
- `tables/`
- `report/`
- `schema.sql`
- `queries.sql`
- `requirements.txt`

### Database Design
The database has 5 tables:

- `episodes`
- `event_types`
- `events`
- `fatalities`
- `locations`

The ERD is available in `report/ERD_Storm_Data.png`

### Data Cleaning

These data cleaning steps are performed in `load_data.py`:

- Convert `DAMAGE_PROPERTY` and `DAMAGE_CROPS` values to numeric dollar amounts
- Treat missing damage values as 0
- Convert `BEGIN_DATE_TIME` and `END_DATE_TIME` to datetime values
- Standardize timezone values to UTC offsets
- Retain valid NOAA reporting regions which includes major bodies of water and US territories
- Check for duplicate primary keys
- Remove duplicate episode records across years
- Strip whitespace from text fields

## Reproducibility 

All commands should be run from the project root directory. 

### 1. Clone the repository 

```bash
git clone https://github.com/kayleighbudn/storm-project-budnick.git storm-project-budnick
```

### 2. Set up new Python environment

```bash
python3 -m venv venv

```
Activate the environment:

```bash
source venv/bin/activate
```

Go inside project directory:

```bash
cd storm-project-budnick
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

All subsequent Python commands should be run with this environment activated.

### 3. Download NOAA data

```bash
python scripts/download.py
```

Downloads NOAA Storm Events files for 2015-2020 and records downloaded file version.

### 4. Create the database schema

```bash
sqlite3 storm.db < schema.sql
```

### 5. Load and clean data

```bash  
python scripts/load_data.py
```

Expected output:
    `All validation checks passed. Data load complete!`

Cleans, validates, and loads NOAA data into a normalized SQLite database.

### 6. Verify database tables

Run: 

```bash 
sqlite3 storm.db
```

Then, inside of sqlite3: 

```bash
.tables
```

And, to exit sqlite3:

```bash

.quit

```

Expected output:
   `episodes, event_types, events, fatalities, locations`

### 7. Run analysis queries

```bash
sqlite3 storm.db < queries.sql
```

### 8. Test parameterized lookup function

```bash
python scripts/events_lookup.py

```

Runs a query that lets a user retrieve events for a specific state in a specific year.

### 9. Generate analysis figures and table

```bash

python scripts/analysis.py

```

### 10. Generating the report

The final report was created using Quarto. Quarto must be installed separately from the Python packages in `requirements.txt`. 

To check whether Quarto is installed:

```bash
quarto --version
```

If Quarto is not installed, follow official  installation instructions:
https://quarto.org/docs/get-started/ 

To generate the PDF report:

```bash

quarto render report/Report.qmd 

```








