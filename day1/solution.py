import sqlite3
from aocd import get_data

# data is a string where each value is separated by a newline character
day1 = get_data(day=1, year=2026)
day1_ints = [int(x) for x in day1.splitlines()]

# connect to the db and create a table to store the data
connection = sqlite3.connect('day1/day1.db')
cursor = connection.cursor()
# drop first from prior runs
cursor.execute('''DROP TABLE IF EXISTS day1''')
connection.commit()
cursor.execute('''CREATE TABLE IF NOT EXISTS day1 (
                    id INTEGER
                )''')
cursor.executemany('INSERT INTO day1 (id) VALUES (?)', [(x,) for x in day1_ints])
connection.commit()

# select the three most common ids, calculate the product, round it to nearest int, and cast
cursor.execute('WITH counts AS (SELECT id FROM day1 group by id order by count(id) desc limit 3) SELECT CAST(ROUND(EXP(SUM(LN(id)))) AS INTEGER) FROM counts')
most_common_ids = cursor.fetchall()[0][0]

# select the three least common ids, calculate the product, round it to nearest int, and cast
cursor.execute('WITH counts AS (SELECT id FROM day1 group by id order by count(id) asc limit 3) SELECT CAST(ROUND(EXP(SUM(LN(id)))) AS INTEGER) FROM counts')
least_common_ids = cursor.fetchall()[0][0]

connection.close()

print(f"star 1: {most_common_ids}")
print(f"star 2: {least_common_ids}")