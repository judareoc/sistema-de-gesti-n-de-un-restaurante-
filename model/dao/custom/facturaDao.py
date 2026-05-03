# model/dao/custom/facturaDao.py

import sqlite3

class FacturaDAO:

    def __init__(self):
        self.conn = sqlite3.connect("restaurant.db")

    def create(self, pedido_id, total):
        query = """
        INSERT INTO facturas (pedido_id, total, fecha)
        VALUES (?, ?, datetime('now'))
        """
        cursor = self.conn.execute(query, (pedido_id, total))
        self.conn.commit()
        return cursor.lastrowid