class Producto:

    def __init__(self, codigo, nombre, precio, stock):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__precio = precio
        self.__stock = stock

    @property
    def codigo(self):
        return self.__codigo

    @property
    def nombre(self):
        return self.__nombre

    @property
    def precio(self):
        return self.__precio

    @property
    def stock(self):
        return self.__stock

    def hay_stock(self, cantidad):
        return self.__stock + cantidad >= 0

    def modificar_stock(self, cantidad):

        if self.hay_stock(cantidad):
            self.__stock += cantidad
            return True

        return False