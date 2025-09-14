import sqlite3 as sl
con = sl.connect('data.db')

with con:
    data = con.execute("SELECT * FROM USER")
    for row in data:
        print(row)