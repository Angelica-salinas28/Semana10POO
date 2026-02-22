
# Gestiona los productos y el manejo de archivos

import os
from modelos.producto import Producto


class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    # CARGAR INVENTARIO

    def cargar_desde_archivo(self):
        """
        Carga productos desde inventario.txt
        Si no existe el archivo, lo crea.
        """
        try:
            if not os.path.exists(self.archivo):
                open(self.archivo, "w").close()

            with open(self.archivo, "r", encoding="utf-8") as f:
                for linea in f:
                    producto = Producto.desde_linea(linea)
                    if producto:
                        self.productos.append(producto)

            print("✔ Inventario cargado correctamente.")

        except PermissionError:
            print("❌ No tienes permisos para leer el archivo.")
        except Exception as e:
            print(f"❌ Error inesperado al cargar archivo: {e}")

    # GUARDAR INVENTARIO

    def guardar_en_archivo(self):
        """
        Sobrescribe el archivo con la información actual.
        """
        try:
            with open(self.archivo, "w", encoding="utf-8") as f:
                for producto in self.productos:
                    f.write(str(producto) + "\n")

            print("✔ Cambios guardados en el archivo.")

        except PermissionError:
            print("❌ No tienes permisos para escribir en el archivo.")
        except Exception as e:
            print(f"❌ Error inesperado al guardar: {e}")

  
    # MÉTODOS CRUD
 

    def agregar_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("❌ El ID ya existe.")
                return

        self.productos.append(producto)
        self.guardar_en_archivo()
        print("✔ Producto agregado correctamente.")

    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                self.guardar_en_archivo()
                print("✔ Producto eliminado correctamente.")
                return

        print("❌ Producto no encontrado.")

    def actualizar_producto(self, id_producto, cantidad, precio):
        for p in self.productos:
            if p.get_id() == id_producto:
                p.set_cantidad(cantidad)
                p.set_precio(precio)
                self.guardar_en_archivo()
                print("✔ Producto actualizado correctamente.")
                return

        print("❌ Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        resultados = []
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                resultados.append(p)
        return resultados

    def mostrar_inventario(self):
        if not self.productos:
            print("Inventario vacío.")
            return

        print("\n--- INVENTARIO ---")
        for p in self.productos:
            print(
                f"ID: {p.get_id()} | "
                f"Nombre: {p.get_nombre()} | "
                f"Cantidad: {p.get_cantidad()} | "
                f"Precio: ${p.get_precio()}"
            )