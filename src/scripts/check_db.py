from pathlib import Path

# This script lives in <repo>/src/scripts/, the data files in <repo>/data/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
import sqlite3
conn = sqlite3.connect('/opt/data/home/git/driving-school-app/src/backend/driving_theory.db')
c = conn.cursor()
c.execute('SELECT COUNT(*) FROM questions')
print('Questions:', c.fetchone()[0])
c.execute('SELECT COUNT(*) FROM categories')
print('Categories:', c.fetchone()[0])
c.execute('SELECT COUNT(*) FROM road_signs')
print('Road signs:', c.fetchone()[0])
c.execute('SELECT name, (SELECT COUNT(*) FROM questions WHERE category_id = c.id) as qcount FROM categories c')
for row in c.fetchall():
    print(f'  {row[0]}: {row[1]} questions')
conn.close()