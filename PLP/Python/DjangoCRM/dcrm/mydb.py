import mysql.connector



dataBase = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="12345"
    )

# preparing a cursor object
cursorObject = dataBase.cursor()
cursorObject.execute("CREATE DATABASE IF NOT EXISTS eldercore")
print("All Done!")