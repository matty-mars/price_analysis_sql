import sqlite3

# Create connection object that forms the "connection" between the sql database
# and the interface, through which a cursor object can be created to execute 
# queries. 
con = sqlite3.connect("broad_money.db")

# Create cursor for this connection object
cur = con.cursor()

# Execute SQL queries:
cur.execute(""" """)