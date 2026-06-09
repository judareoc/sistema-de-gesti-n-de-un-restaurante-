import sqlite3
import json
from datetime import datetime

class HistorialDAO:

    def __init__(self):
        self.conn = sqlite3.connect("restaurant.db")

    def registrar(self, entidad, entidad_id, accion, antes, despues):
        query = """
        INSERT INTO historial_operaciones
        (entidad, entidad_id, accion, datos_antes, datos_despues, fecha)
        VALUES (?, ?, ?, ?, ?, ?)
        """

        self.conn.execute(query, (
            entidad,
            entidad_id,
            accion,
            json.dumps(antes),
            json.dumps(despues),
            datetime.now().isoformat()
        ))

        self.conn.commit()