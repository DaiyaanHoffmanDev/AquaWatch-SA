import sqlite3

database = "waterinfo.db" # Database name = waterinfo.db

def create_table():
    connection = sqlite3.connect(database) # Send and create a connection request to the database

    connection.execute("""
        CREATE TABLE IF NOT EXISTS water_readings (
            id INTEGER PRIMARY KEY,
            household_id INTEGER,
            date TEXT,
            litres_used INTEGER
        )
    """)                                                                # Table will store ID (int-whole number), house number (int-whole number), date and litres used (int-whole number)
    connection.commit()
    connection.close()


def save_reading(household_id, date, litres_used):
    connection = sqlite3.connect(database)

    connection.execute( "INSERT INTO water_readings (household_id, date, litres_used) VALUES (?, ?, ?)",        # SQL command to insert data into database
        (household_id, date, litres_used)
    )
    connection.commit()
    connection.close()


def get_readings(): # Retrive saved data from the datbase
    connection = sqlite3.connect(database)

    result = connection.execute("SELECT * FROM water_readings")         # SQL command to retrieve data from the database and store in variable (result)
    readings = result.fetchall()            # returns all the rows as a list of tuples
    connection.close()
    return readings