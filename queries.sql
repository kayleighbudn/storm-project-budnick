-- NOAA Storm Events Database Queries
-- Kayleigh Budnick
-- STAT 3205

-- Question 1: What are the top 10 event types that occur most often?
SELECT 'Q1: What are the top 10 event types that occur most often?';

SELECT et.event_type,
    COUNT(*) AS num_events
FROM events e
JOIN event_types et
ON e.event_type_id = et.event_type_id
GROUP BY et.event_type
ORDER BY num_events DESC
LIMIT 10;

-- Question 2: What are the top 10 states with the most events?
SELECT 'Q2: What are the top 10 states with the most events?';

SELECT state,
    COUNT(*) AS num_events
FROM events
GROUP BY state
ORDER BY num_events DESC
LIMIT 10;


-- Question 3: What are the top 5 months that have the most events?
SELECT 'Q3: What are the top 5 months that have the most events?';

SELECT month_name,
       COUNT(*) AS num_events
FROM events
GROUP BY month_name
ORDER BY num_events DESC
LIMIT 5;

-- Question 4: What are the top 10 event types that caused the most fatalities?
SELECT 'Q4: What are the top 10 event types that caused the most fatalities?';

SELECT et.event_type,
    COUNT(f.fatality_id) AS num_fatalities
FROM fatalities f
JOIN events e
ON f.event_id = e.event_id
JOIN event_types et
ON e.event_type_id = et.event_type_id
GROUP BY et.event_type
ORDER BY num_fatalities DESC
LIMIT 10;

-- Question 5: Which events had above average property damage?
SELECT 'Q5: Which events had above average property damage?';

SELECT event_id,
    state,
    damage_property 
FROM events
WHERE damage_property >
(
    SELECT AVG(damage_property)
    FROM events 
)
ORDER BY damage_property DESC
LIMIT 10;

-- Question 6: What are the top 10 event type and state combinations that have the highest total property damage?
SELECT 'Q6: What are the top 10 event type and state combinations that have the highest total property damage?';

SELECT et.event_type,
    state,
    SUM(damage_property) AS total_damage
FROM events e
JOIN event_types et
ON e.event_type_id = et.event_type_id
GROUP BY et.event_type, state
ORDER BY total_damage DESC
LIMIT 10;

-- Remove existing indexes just in case they already exist
DROP INDEX IF EXISTS idx_events_state;
DROP INDEX IF EXISTS idx_events_event_type;

-- Query plan before index
SELECT 'Query plan before index:';

EXPLAIN QUERY PLAN
SELECT *
FROM events
WHERE state = 'CONNECTICUT';

-- Create index on state
CREATE INDEX idx_events_state
ON events(state);

-- Query plan after state index
SELECT 'Query plan after index:';

EXPLAIN QUERY PLAN
SELECT *
FROM events
WHERE state = 'CONNECTICUT';

-- Create second index on event type
CREATE INDEX idx_events_event_type
ON events(event_type_id);


