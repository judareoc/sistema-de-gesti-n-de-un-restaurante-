# reporte_dao.py

class ReporteDAO:

    def ventas_por_dia(self):
        query = """
        SELECT DATE(fecha_emision) as fecha, SUM(total) as total
        FROM factura
        GROUP BY fecha
        """
        return self.conn.execute(query).fetchall()