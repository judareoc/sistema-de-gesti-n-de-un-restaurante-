import sqlite3
from model.vo.PedidoVO import PedidoVO

class PedidoDAO:

    def __init__(self):
        self.conn = sqlite3.connect("restaurant.db")
        self.conn.row_factory = sqlite3.Row

    def create(self, vo: PedidoVO):
        query = """
        INSERT INTO pedidos (cliente_id, mesa_id, total, estado, es_reversion, pedido_original_id)
        VALUES (?, ?, ?, ?, ?, ?)
        """

        cursor = self.conn.execute(query, (
            vo.id_cliente,
            vo.id_mesa,
            vo.total,
            vo.estado,
            vo.es_reversion,
            vo.pedido_original_id
        ))

        self.conn.commit()
        return cursor.lastrowid
    
    def get_by_id(self, pedido_id):

        query = """
        SELECT *
        FROM pedidos
        WHERE id = ?
        """

        row = self.conn.execute(query, (pedido_id,)).fetchone()

        if not row:
            return None

        return PedidoVO(
            id_pedido=row["id"],
            id_cliente=row["cliente_id"],
            id_mesa=row["mesa_id"],
            total=row["total"],
            estado=row["estado"],
            es_reversion=row["es_reversion"],
            pedido_original_id=row["pedido_original_id"]
        )
        
        
        
        
    def get_all(self):

        query = """
        SELECT *
        FROM pedidos
        """

        rows = self.conn.execute(query).fetchall()

        pedidos = []

        for row in rows:

            pedidos.append(
                PedidoVO(
                    id_pedido=row["id"],
                    id_cliente=row["cliente_id"],
                    id_mesa=row["mesa_id"],
                    total=row["total"],
                    estado=row["estado"],
                    es_reversion=row["es_reversion"],
                    pedido_original_id=row["pedido_original_id"]
                )
            )

        return pedidos
    
    def update(self, vo: PedidoVO):

        query = """
        UPDATE pedidos
        SET cliente_id=?,
            mesa_id=?,
            total=?,
            estado=?,
            es_reversion=?,
            pedido_original_id=?
        WHERE id=?
        """

        self.conn.execute(query, (

            vo.id_cliente,
            vo.id_mesa,
            vo.total,
            vo.estado,
            vo.es_reversion,
            vo.pedido_original_id,
            vo.id_pedido

        ))

        self.conn.commit()
        
    def delete(self, pedido_id):

        query = """
        DELETE FROM pedidos
        WHERE id=?
        """

        self.conn.execute(query, (pedido_id,))
        self.conn.commit()
            
    def update_estado(self, pedido_id, estado):
        query = "UPDATE pedidos SET estado=? WHERE id=?"
        self.conn.execute(query, (estado, pedido_id))
        self.conn.commit()
        
    def update_total(self, pedido_id, total):
        query = "UPDATE pedidos SET total=? WHERE id=?"
        self.conn.execute(query, (total, pedido_id))
        self.conn.commit()
            
    def get_estado(self, pedido_id):
        query = "SELECT estado FROM pedidos WHERE id = ?"
        row = self.conn.execute(query, (pedido_id,)).fetchone()
        return row[0] if row else None
    