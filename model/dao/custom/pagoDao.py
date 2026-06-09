import sqlite3


class PagoDAO:

    def __init__(self):
        self.conn = sqlite3.connect("restaurant.db")
        self.conn.row_factory = sqlite3.Row

    # ==========================
    # CREATE
    # ==========================
    def create(self, factura_id, monto, metodo):

        query = """
        INSERT INTO pagos
        (
            factura_id,
            monto,
            metodo,
            estado
        )
        VALUES
        (
            ?,
            ?,
            ?,
            ?
        )
        """

        cursor = self.conn.execute(
            query,
            (
                factura_id,
                monto,
                metodo,
                "pagado"
            )
        )

        self.conn.commit()

        return cursor.lastrowid

    # ==========================
    # READ BY ID
    # ==========================
    def get_by_id(self, pago_id):

        query = """
        SELECT *
        FROM pagos
        WHERE id = ?
        """

        return self.conn.execute(
            query,
            (pago_id,)
        ).fetchone()

    # ==========================
    # READ ALL
    # ==========================
    def get_all(self):

        query = """
        SELECT *
        FROM pagos
        """

        return self.conn.execute(
            query
        ).fetchall()

    # ==========================
    # UPDATE
    # ==========================
    def update(self, pago_id, monto, metodo, estado):

        query = """
        UPDATE pagos
        SET monto = ?,
            metodo = ?,
            estado = ?
        WHERE id = ?
        """

        self.conn.execute(
            query,
            (
                monto,
                metodo,
                estado,
                pago_id
            )
        )

        self.conn.commit()

    # ==========================
    # UPDATE ESTADO
    # ==========================
    def update_estado(self, pago_id, estado):

        query = """
        UPDATE pagos
        SET estado = ?
        WHERE id = ?
        """

        self.conn.execute(
            query,
            (
                estado,
                pago_id
            )
        )

        self.conn.commit()

    # ==========================
    # DELETE
    # ==========================
    def delete(self, pago_id):

        query = """
        DELETE
        FROM pagos
        WHERE id = ?
        """

        self.conn.execute(
            query,
            (pago_id,)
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