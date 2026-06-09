import sqlite3


class ReservaDAO:

    def __init__(self):
        self.conn = sqlite3.connect("restaurant.db")
        self.conn.row_factory = sqlite3.Row

    def create(self, vo):

        query = """
        INSERT INTO reservas
        (cliente_id, mesa_id, fecha, estado)
        VALUES (?, ?, ?, ?)
        """

        cursor = self.conn.execute(
            query,
            (
                vo.id_cliente,
                vo.id_mesa,
                vo.fecha,
                vo.estado
            )
        )

        self.conn.commit()
        return cursor.lastrowid

    def get_by_id(self, reserva_id):

        query = """
        SELECT *
        FROM reservas
        WHERE id = ?
        """

        return self.conn.execute(
            query,
            (reserva_id,)
        ).fetchone()

    def get_all(self):

        query = "SELECT * FROM reservas"

        return self.conn.execute(
            query
        ).fetchall()

    def update(self, vo):

        query = """
        UPDATE reservas
        SET cliente_id=?,
            mesa_id=?,
            fecha=?,
            estado=?
        WHERE id=?
        """

        self.conn.execute(
            query,
            (
                vo.id_cliente,
                vo.id_mesa,
                vo.fecha,
                vo.estado,
                vo.id_reserva
            )
        )

        self.conn.commit()

    def delete(self, reserva_id):

        query = """
        DELETE FROM reservas
        WHERE id=?
        """

        self.conn.execute(
            query,
            (reserva_id,)
        )

        self.conn.commit()

    def confirmar_reserva(self, reserva_id):

        query = """
        UPDATE reservas
        SET estado='confirmada'
        WHERE id=?
        """

        self.conn.execute(
            query,
            (reserva_id,)
        )

        self.conn.commit()

    def cancelar_reserva(self, reserva_id):

        query = """
        UPDATE reservas
        SET estado='cancelada'
        WHERE id=?
        """

        self.conn.execute(
            query,
            (reserva_id,)
        )

        self.conn.commit()
        
    def update_estado(self, reserva_id, estado):

        query = """
        UPDATE reservas
        SET estado=?
        WHERE id=?
        """

        self.conn.execute(
            query,
            (estado, reserva_id)
        )

        self.conn.commit()