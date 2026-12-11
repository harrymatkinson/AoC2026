import sqlite3
from aocd import get_data

# data is a string where each value is separated by a newline character
day2 = get_data(day=2, year=2026)
day2 = "r" + day2
program = list(day2)

waypoints = ["r", "o", "y", "g", "b", "v"]

# connect to the db and create a table to store the data
connection = sqlite3.connect('day2/day2.db')
cursor = connection.cursor()
# drop first from prior runs
cursor.execute('''DROP TABLE IF EXISTS day2''')
connection.commit()
cursor.execute('''CREATE TABLE IF NOT EXISTS day2 (
                    waypoint STRING,
                    position INTEGER
                )''')
cursor.executemany('INSERT INTO day2 (waypoint, position) VALUES (?, ?)', [(x, waypoints.index(x)) for x in program])
connection.commit()

# logic for the answer needs 2 CTEs
# 1. calc differences between adjacent waypoints
# 2. calc the distances based on the differences - we need to add 6 if the waypoint jumps to the next set
# the answer is just the sum of #2
cursor.execute('''
                WITH
                diffs AS (
                    SELECT
                        waypoint,
                        position,
                        position - LAG(position) OVER () AS diff
                    FROM day2
                ),
                distances AS (
                    SELECT
                        waypoint,
                        position,
                        diff,
                        CASE
                            WHEN diff <= 0 THEN 6 + diff
                            ELSE diff
                        END AS distance
                    FROM diffs
                )
                SELECT
                    SUM(distance)
                FROM distances
               ''')
first_distance = cursor.fetchall()[0][0]

# for the second answer, the different waypoint values need a ranking system to reorder them correctly
# the other logic is the same
# r starts - RANK 0
# v is furthest from r - RANK 1
# b is furthest from v - RANK 2
# g is furthest from b - RANK 3
# y is furthest from g - RANK 4
# o is furthest from y - RANK 5
cursor.execute('''
                WITH
                ranks AS (
                    SELECT
                        waypoint,
                        position,
                        CASE
                            WHEN waypoint = 'r' THEN 0
                            WHEN waypoint = 'v' THEN 1
                            WHEN waypoint = 'b' THEN 2
                            WHEN waypoint = 'g' THEN 3
                            WHEN waypoint = 'y' THEN 4
                            WHEN waypoint = 'o' THEN 5
                        END AS rank
                    FROM day2
                    ORDER BY rank ASC
                ),
                diffs AS (
                    SELECT
                        waypoint,
                        position,
                        position - LAG(position) OVER () AS diff
                    FROM ranks
                ),
                distances AS (
                    SELECT
                        waypoint,
                        position,
                        diff,
                        CASE
                            WHEN diff <= 0 THEN 6 + diff
                            ELSE diff
                        END AS distance
                    FROM diffs
                )
                SELECT
                    SUM(distance)
                FROM distances
               ''')
second_distance = cursor.fetchall()[0][0]

connection.close()

print(f"star 1: {first_distance}")
print(f"star 2: {second_distance}")