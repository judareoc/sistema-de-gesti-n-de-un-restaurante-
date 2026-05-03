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
    
    def update_estado(self, pedido_id, estado):
        query = "UPDATE pedidos SET estado=? WHERE id=?"
        self.conn.execute(query, (estado, pedido_id))
        self.conn.commit()
        
    def update_total(self, pedido_id, total):
        query = "UPDATE pedidos SET total=? WHERE id=?"
        self.conn.execute(query, (total, pedido_id))
        self.conn.commit()
            
    