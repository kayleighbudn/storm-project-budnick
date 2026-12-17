import sqlite3

# Parameterized lookup query
# Used to get events for a specific state in a specific year
def lookup_events(state, year):
    conn = sqlite3.connect("storm.db")
    query = """
    SELECT event_id,
        state,
        year,
        event_narrative
    FROM events 
    WHERE state = ?
      AND year = ?
    """

    results = conn.execute(
        query, 
        (state, year)
    )

    for row in results:
        print(row)

    conn.close()

print("Testing parameterized function, where state = CONNECTICUT and year = 2020")
lookup_events("CONNECTICUT", 2020)

print("\n Paremeterized function ran successfully.")