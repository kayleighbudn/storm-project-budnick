DROP TABLE IF EXISTS locations;
DROP TABLE IF EXISTS fatalities;
DROP TABLE IF EXISTS events;
DROP TABLE IF EXISTS event_types;
DROP TABLE IF EXISTS episodes;

CREATE TABLE episodes (
    episode_id INTEGER PRIMARY KEY,
    episode_narrative TEXT
);

CREATE TABLE event_types (
    event_type_id INTEGER PRIMARY KEY,
    event_type TEXT UNIQUE
);

CREATE TABLE events (
    event_id INTEGER PRIMARY KEY,
    episode_id INTEGER,
    event_type_id INTEGER,

    state TEXT,
    state_fips INTEGER,
    year INTEGER,
    month_name TEXT,

    begin_date_time TEXT,
    end_date_time TEXT,
    cz_timezone INTEGER,

    injuries_direct INTEGER,
    injuries_indirect INTEGER,

    deaths_direct INTEGER,
    deaths_indirect INTEGER,

    damage_property INTEGER,
    damage_crops INTEGER,

    magnitude REAL,
    magnitude_type TEXT,

    event_narrative TEXT,

    FOREIGN KEY (episode_id)
        REFERENCES episodes(episode_id),

    FOREIGN KEY (event_type_id)
        REFERENCES event_types(event_type_id)
);

CREATE TABLE fatalities (
    fatality_id INTEGER PRIMARY KEY,
    event_id INTEGER,

    fatality_type TEXT,
    fatality_date TEXT,
    fatality_age INTEGER,
    fatality_sex TEXT,
    fatality_location TEXT,

    FOREIGN KEY (event_id)
        REFERENCES events(event_id)
);

CREATE TABLE locations (
    event_id INTEGER,
    location_index INTEGER,

    location TEXT,
    range REAL,
    azimuth TEXT,

    latitude REAL,
    longitude REAL,

    lat2 INTEGER,
    lon2 INTEGER,

    PRIMARY KEY (event_id, location_index),

    FOREIGN KEY (event_id)
        REFERENCES events(event_id)
);