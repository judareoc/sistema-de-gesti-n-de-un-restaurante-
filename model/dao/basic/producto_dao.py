from model.vo.ProductoVO import ProductoVO
from .producto_model import ProductoModel

class ProductoDAO:

    def create(self, vo: ProductoVO):
        obj = ProductoModel.create(
            nombre=vo.nombre,
            descripcion=vo.descripcion,
            precio=vo.precio,
            disponible=vo.disponible
        )
        return obj.id

    def get_all(self):
        return [
            ProductoVO(
                id_producto=p.id,
                nombre=p.nombre,
                descripcion=p.descripcion,
                precio=p.precio,
                disponible=p.disponible,
                tiempo_prep=0
            )
            for p in ProductoModel.select()
        ]