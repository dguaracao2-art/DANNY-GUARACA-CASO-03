from modelo.producto import Producto
from modelo.inventario import Inventario

def main():
    print("=" * 60)
    print("  SISTEMA DE INVENTARIO DE TIENDA DE COLEGIO  ")
    print("=" * 60)


# Crear inventario
inventario = Inventario()

# Agregar productos
p1 = Producto("P001", "Cuaderno", 2.50, 20)
p2 = Producto("P002", "Lápiz", 0.50, 50)
p3 = Producto("P003", "Borrador", 0.75, 15)

inventario.agregar_producto(p1)
inventario.agregar_producto(p2)
inventario.agregar_producto(p3)


inventario.actualizar_stock("P001", 10)

# Reducir stock
inventario.actualizar_stock("P002", -20)


resultado = inventario.actualizar_stock("P003", -30)

if not resultado:
    print("No hay suficiente stock para realizar la operación.")

# Mostrar stock final
stock_final = inventario.consultar_stock("P001")

print(f"Stock final de Cuaderno: {stock_final}") 


if __name__ == "__main__":
    main()