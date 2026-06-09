import sqlite3
from datetime import datetime


class FacturaDAO:

    def __init__(self):
        self.conn = sqlite3.connect("restaurant.db")
        self.conn.row_factory = sqlite3.Row

    # ==========================
    # CREATE
    # ==========================
    def create(self, pedido_id, total):

        query = """
        INSERT INTO facturas
        (
            pedido_id,
            total,
            fecha
        )
        VALUES
        (
            ?,
            ?,
            ?
        )
        """

        cursor = self.conn.execute(
            query,
            (
                pedido_id,
                total,
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            )
        )

        self.conn.commit()

        return cursor.lastrowid

    # ==========================
    # READ BY ID
    # ==========================
    def get_by_id(self, factura_id):

        query = """
        SELECT *
        FROM facturas
        WHERE id = ?
        """

        return self.conn.execute(
            query,
            (factura_id,)
        ).fetchone()

    # ==========================
    # READ ALL
    # ==========================
    def get_all(self):

        query = """
        SELECT *
        FROM facturas
        """

        return self.conn.execute(
            query
        ).fetchall()

    # ==========================
    # DELETE
    # ==========================
    def delete(self, factura_id):

        query = """
        DELETE
        FROM facturas
        WHERE id = ?
        """

        self.conn.execute(
            query,
            (factura_id,)
        )

        self.conn.commit()
            
    def update(self, factura_id, total):

        query = """
        UPDATE facturas
        SET total = ?
        WHERE id = ?
        """

        self.conn.execute(
            query,
            (
                total,
                factura_id
            )
        )

        self.conn.commit()
        
    def get_pedido_id(self, factura_id):

        query = """ 
        SELECT pedido_id
        FROM facturas
        WHERE id = ?
        """

        row = self.conn.execute(
            query,
            (factura_id,)
        ).fetchone()

        return row["pedido_id"] if row else None