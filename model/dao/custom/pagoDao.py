import sqlite3



class PagoDAO:

    def __init__(self):
        self.conn = sqlite3.connect("restaurant.db")

    def registrar(self, factura_id, monto, metodo):
        query = """
        INSERT INTO pagos (factura_id, monto, metodo, estado)
        VALUES (?, ?, ?, 'pagado')
        """

        self.conn.execute(query, (factura_id, monto, metodo))
        self.conn.commit()