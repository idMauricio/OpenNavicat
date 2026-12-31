from pathlib import Path
import sqlite3
import duckdb
root=Path('/output')
root.mkdir(parents=True,exist_ok=True)
data=[(1,'Ana Souza','Porto Alegre'),(2,'Bruno Silva','Santa Maria'),(3,'Carla Oliveira','Júlio de Castilhos')]
for name,db in [('loja_teste.sqlite',sqlite3),('loja_teste.duckdb',duckdb)]:
    c=db.connect(str(root/name))
    try:
        c.execute('CREATE TABLE IF NOT EXISTS clientes (id INTEGER PRIMARY KEY, nome VARCHAR(120), cidade VARCHAR(80))')
        c.execute('DELETE FROM clientes')
        c.executemany('INSERT INTO clientes VALUES (?,?,?)',data)
        c.commit()
    finally:
        c.close()
