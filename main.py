import csv 

import sqlite3 

con=sqlite3.connect("users.db")

cur=con.cursor()

cur.execute(
    "CREATE TABLE users (user_id,anime_id,rating)"
)

with open ("user-filtered.csv" , "r" ,) as file:
    reader = csv.reader(file)
    

    cur.executemany(
        "INSERT INTO users VALUES (?, ?, ?)",
        reader
    )

    con.commit()

con.close()