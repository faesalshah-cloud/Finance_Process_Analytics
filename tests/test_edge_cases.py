import unittest
import sqlite3
from pathlib import Path
class EdgeTests(unittest.TestCase):
    def test_ageing_boundaries(self):
        with sqlite3.connect(':memory:') as db:
            db.execute('CREATE TABLE source(amount,paid,asof_day,due_day)')
            db.executemany('INSERT INTO source VALUES(?,?,?,?)',[(100,0,100,100),(100,20,100,70),(100,0,100,69),(100,100,100,1)])
            sql=(Path(__file__).resolve().parents[1]/'sql/receivables.sql').read_text()
            rows=db.execute(sql).fetchall()
            self.assertEqual([r[-1] for r in rows],['current','1-30','31-60','closed'])
            self.assertEqual(rows[1][-3],80)
