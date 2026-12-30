"""Experimento simulado. Ejecutar con Python 3.10+ sin instalar paquetes."""
import csv
import random
import sqlite3
from pathlib import Path
from math import sqrt

ROOT = Path(__file__).resolve().parent
rng = random.Random(31415)
db = sqlite3.connect(":memory:")
db.row_factory = sqlite3.Row
db.execute("""CREATE TABLE visitas(id INTEGER PRIMARY KEY, grupo TEXT,
    venta INTEGER, costo INTEGER, descuento INTEGER,
    CHECK (venta >= descuento AND costo >= 0))""")
# Por diseño, el incentivo mayor genera más ventas, pero subsidia más pedidos.
grupos = ['Control', 'A', 'B'] * 10000
rng.shuffle(grupos)
for i, grupo in enumerate(grupos):
    prob, bono = {'Control': (.20, 0), 'A': (.25, 15), 'B': (.27, 30)}[grupo]
    venta = rng.choice([100, 140, 180, 220, 260]) if rng.random() < prob else 0
    costo = venta * 45 // 100
    db.execute('INSERT INTO visitas VALUES (?,?,?,?,?)',
               (i, grupo, venta, costo, bono if venta else 0))
db.executescript((ROOT/'metricas.sql').read_text(encoding='utf-8'))
rows = list(db.execute('SELECT * FROM resumen ORDER BY subsidio'))
assert len(rows) == 3 and all(r['n'] == 10000 for r in rows)
assert db.execute('SELECT COUNT(*) FROM detalle WHERE venta=0 AND margen<>0').fetchone()[0] == 0
with (ROOT/'resultados.csv').open('w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow([*rows[0].keys(), 'delta_margen','inferior','superior'])
    for r in rows:
        base = rows[0]
        delta = r['margen_visita'] - base['margen_visita']
        # Bonferroni para dos contrastes frente al control, 95% familiar.
        radio = 2.241403 * sqrt(sum(t['varianza']/t['n'] for t in [base,r]))
        extra = [delta, delta-radio, delta+radio] if r['grupo'] != 'Control' else [None]*3
        w.writerow([round(x,4) if isinstance(x,float) else x for x in [*r,*extra]])
print((ROOT/'resultados.csv').read_text(encoding='utf-8'))
