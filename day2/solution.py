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
                    sum(distance)
                FROM distances
               ''')
first_distance = cursor.fetchall()[0][0]
print(f"star 1: {first_distance}")

# program = ["o", "b", "b", "v", "b"]

# program = list(day2)

# distance = 0
# prev_c = "r"
# for c in program:
#     position = waypoints.index(c)
#     prev_position = waypoints.index(prev_c)
#     if position <= prev_position:
#         distance += (6 + position - prev_position)
#     else:
#         distance += (position - prev_position)
#     prev_c = c

# print(distance)