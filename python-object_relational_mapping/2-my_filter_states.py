#!/usr/bin/python3
"""Displays all states from hbtn_0e_0_usa whose name matches the argument."""
import sys
import MySQLdb


if __name__ == "__main__":
    db = MySQLdb.connect(host="localhost", port=3306,
                         user=sys.argv[1], passwd=sys.argv[2],
                         db=sys.argv[3])
    cur = db.cursor()
    query = ("SELECT * FROM states WHERE BINARY name = '{}' "
             "ORDER BY states.id ASC").format(sys.argv[4])
    cur.execute(query)
    for row in cur.fetchall():
        print(row)
    cur.close()
    db.close()
