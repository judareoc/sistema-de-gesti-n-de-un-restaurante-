import sqlite3

def init_db():
    conn = sqlite3.connect("restaurant.db")
    cursor = conn.cursor()

    with open("db/schema.sql", "r", encoding="utf-8") as f:
        sql_script = f.read()

    cursor.executescript(sql_script)

    conn.commit()
    conn.close()

    print("✅ Base de datos creada correctamente")
    
def seed_data():
    conn = sqlite3.connect("restaurant.db")
    cursor = conn.cursor()

    cursor.execute("INSERT INTO mesas (numero, capacidad) VALUES (1, 4)")
    cursor.execute("INSERT INTO mesas (numero, capacidad) VALUES (2, 2)")

    cursor.execute("INSERT INTO productos (nombre, precio) VALUES ('Hamburguesa', 15000)")
    cursor.execute("INSERT INTO productos (nombre, precio) VALUES ('Pizza', 20000)")

    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    seed_data()
