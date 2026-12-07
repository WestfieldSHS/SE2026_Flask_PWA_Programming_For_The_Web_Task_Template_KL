import sqlite3 as sql

def listSet():
  con = sql.connect("database/data_source.db")
  cur = con.cursor()
  data = cur.execute('SELECT * FROM sets').fetchall()
  con.close()
  return data

def listSetByExpansion(expansion):
    with sql.connect("database/data_source.db") as con:
        cur = con.cursor()
        data = cur.execute("SELECT * FROM sets WHERE expansion = ?", (expansion,)).fetchall()
    return data

def sortSetByCards(order):
    with sql.connect("database/data_source.db") as con:
        cur = con.cursor()

        if order == "asc":
            data = cur.execute(
                "SELECT * FROM sets ORDER BY CAST(number_of_cards AS INTEGER) ASC"
            ).fetchall()
        else:
            data = cur.execute(
                "SELECT * FROM sets ORDER BY CAST(number_of_cards AS INTEGER) DESC"
            ).fetchall()

    return data

import sqlite3

# Connect to database
con = sqlite3.connect("data_source.db")
cur = con.cursor()

# Create table
cur.execute("""
    CREATE TABLE IF NOT EXISTS contact_list (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT NOT NULL UNIQUE,
        name TEXT NOT NULL
    )
""")

# Commit changes
con.commit()
con.close()

print("✅ contact_list table created successfully!")

def insertContact(email, name):
    """
    Insert a new contact into the contact_list table.

    Args:
        email (str): Contact's email address
        name (str): Contact's name

    Returns:
        None

    Raises:
        sqlite3.IntegrityError: If email already exists (UNIQUE constraint)
    """
    con = sql.connect("database/data_source.db")
    cur = con.cursor()

    # Using parameterised query to prevent SQL injection
    cur.execute("INSERT INTO contact_list (email, name) VALUES (?, ?)", (email, name))

    con.commit()
    con.close()

def insertContact(email, name):
    """
    Insert a new contact into the contact_list table.

    Raises:
        sqlite3.IntegrityError: If email already exists (UNIQUE constraint)
    """
    with sql.connect("database/data_source.db") as con:
        cur = con.cursor()

        cur.execute(
            "INSERT INTO contact_list (email, name) VALUES (?, ?)", (email, name)
        )