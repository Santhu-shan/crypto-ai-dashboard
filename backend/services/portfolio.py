import sqlite3

def add_asset(symbol,amount,price):

    conn=sqlite3.connect("portfolio.db")

    c=conn.cursor()

    c.execute("CREATE TABLE IF NOT EXISTS portfolio(symbol TEXT,amount REAL,price REAL)")

    c.execute("INSERT INTO portfolio VALUES(?,?,?)",(symbol,amount,price))

    conn.commit()
    conn.close()


def get_portfolio():

    conn=sqlite3.connect("portfolio.db")

    c=conn.cursor()

    rows=c.execute("SELECT * FROM portfolio").fetchall()

    conn.close()

    return rows