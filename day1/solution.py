import sqlite3
from aocd import get_data

# data is a string where each value is separated by a newline character
day1 = get_data(day=1, year=2026)
day1_ints = [int(x) for x in day1.splitlines()]

# connect to the db and create a table to store the data
connection = sqlite3.connect('day1/day1.db')
cursor = connection.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS day1 (
                    id INTEGER
                )''')
cursor.executemany('INSERT INTO day1 (id) VALUES (?)', [(x,) for x in day1_ints])
connection.commit()

# select the three most common ids
cursor.execute('SELECT id FROM day1 group by id order by count(id) desc limit 3')
most_common_ids = cursor.fetchall()

# select the three least common ids
cursor.execute('SELECT id FROM day1 group by id order by count(id) asc limit 3')
least_common_ids = cursor.fetchall()

connection.close()

# calc product of most common ids
product = 1
for id_tuple in most_common_ids:
    product *= id_tuple[0]
# calc product of least common ids
product_least = 1
for id_tuple in least_common_ids:
    product_least *= id_tuple[0]

print(f"star 1: {product}")
print(f"star 2: {product_least}")