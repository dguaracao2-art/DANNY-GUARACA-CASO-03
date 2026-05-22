class Inventario:
    
    def __init__(self):
        self.__productos = []

    def agregar_producto(self, producto):
        self.__productos.append(producto)

    def buscar_producto(self, codigo):

        for producto in self.__productos:
            if producto.codigo == codigo:
                return producto

        return None

    def actualizar_stock(self, codigo, cantidad):

        producto = self.buscar_producto(codigo)

        if producto:
            return producto.modificar_stock(cantidad)

        return False

    def consultar_stock(self, codigo):

        producto = self.buscar_producto(codigo)

        if producto:
            return producto.stock

        return None