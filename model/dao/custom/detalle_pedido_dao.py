import sqlite3
from model.vo.PedidoProductoVO import PedidoProductoVO

class DetallePedidoDAO:

    def __init__(self):
        self.conn = sqlite3.connect("restaurant.db")
        self.conn.row_factory = sqlite3.Row

    def add_producto(self, vo):
        query = """
        INSERT INTO detalle_pedido
        (pedido_id, producto_id, cantidad, precio_unitario)
        VALUES (?, ?, ?, ?)
        """

        self.conn.execute(query, (
            vo.id_pedido,
            vo.id_producto,
            vo.cantidad,
            vo.precio_unitario
        ))

        self.conn.commit()

    def get_by_pedido(self, pedido_id):
        query = """
        SELECT * FROM detalle_pedido WHERE pedido_id = ?
        """
        rows = self.conn.execute(query, (pedido_id,)).fetchall()

        return [
            PedidoProductoVO(
                id_pedido=r["pedido_id"],
                id_producto=r["producto_id"],
                cantidad=r["cantidad"],
                precio_unitario=r["precio_unitario"],
                
            )
            for r in rows
        ]