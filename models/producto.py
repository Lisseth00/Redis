class Producto:
    _productos = {}  # Diccionario que actúa como base de datos
    _id_actual = 1

    def __init__(self, nombre, precio, cantidad):
        self.id = Producto._id_actual
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        Producto._id_actual += 1

    @classmethod
    def crear(cls, nombre, precio, cantidad):
        nuevo = cls(nombre, precio, cantidad)
        cls._productos[nuevo.id] = nuevo
        return nuevo

    @classmethod
    def listar(cls):
        return list(cls._productos.values())

    @classmethod
    def obtener(cls, id_producto):
        return cls._productos.get(id_producto)

    @classmethod
    def actualizar(cls, id_producto, nombre, precio, cantidad):
        if id_producto in cls._productos:
            p = cls._productos[id_producto]
            p.nombre = nombre
            p.precio = precio
            p.cantidad = cantidad
            return True
        return False

    @classmethod
    def eliminar(cls, id_producto):
        if id_producto in cls._productos:
            del cls._productos[id_producto]
            return True
        return False
