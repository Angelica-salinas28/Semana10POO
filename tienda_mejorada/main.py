
# entrada del sistema

from modelos.producto import Producto
from servicios.inventario import Inventario


def menu():
    print("\n===== SISTEMA DE INVENTARIO =====")
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto")
    print("5. Listar inventario")
    print("6. Salir")


def main():
    inventario = Inventario()

    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                id_p = int(input("ID: "))
                nombre = input("Nombre: ")
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))

                producto = Producto(id_p, nombre, cantidad, precio)
                inventario.agregar_producto(producto)

            elif opcion == "2":
                id_p = int(input("ID del producto: "))
                inventario.eliminar_producto(id_p)

            elif opcion == "3":
                id_p = int(input("ID del producto: "))
                cantidad = int(input("Nueva cantidad: "))
                precio = float(input("Nuevo precio: "))
                inventario.actualizar_producto(id_p, cantidad, precio)

            elif opcion == "4":
                nombre = input("Nombre a buscar: ")
                resultados = inventario.buscar_por_nombre(nombre)

                if resultados:
                    for p in resultados:
                        print(
                            f"ID: {p.get_id()} | "
                            f"Nombre: {p.get_nombre()} | "
                            f"Cantidad: {p.get_cantidad()} | "
                            f"Precio: ${p.get_precio()}"
                        )
                else:
                    print("❌ No se encontraron productos.")

            elif opcion == "5":
                inventario.mostrar_inventario()

            elif opcion == "6":
                print("Saliendo del sistema...")
                break

            else:
                print("❌ Opción inválida.")

        except ValueError:
            print("❌ Error: Ingrese valores numéricos válidos.")
        except Exception as e:
            print(f"❌ Error inesperado: {e}")


if __name__ == "__main__":
    main()