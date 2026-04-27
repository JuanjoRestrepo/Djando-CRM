import mysql.connector

dataBase = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="Ju@njito124",
)

# prepare cursor object to execute SQL queries
cursorObject = dataBase.cursor()

# create a database
cursorObject.execute("CREATE DATABASE IF NOT EXISTS elderco")

print("Database created successfully!")
