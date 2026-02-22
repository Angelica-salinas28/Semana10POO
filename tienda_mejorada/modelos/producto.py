
# Representa la entidad principal del sistema

class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self._id = id_producto
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # Getters
    def get_id(self):
        return self._id

    def get_nombre(self):
        return self._nombre

    def get_cantidad(self):
        return self._cantidad

    def get_precio(self):
        return self._precio

    # Setters
    def set_cantidad(self, cantidad):
        self._cantidad = cantidad

    def set_precio(self, precio):
        self._precio = precio

    # Método para guardar en archivo
    def __str__(self):
        return f"{self._id},{self._nombre},{self._cantidad},{self._precio}"

    @staticmethod
    def desde_linea(linea):
        """
        Convierte una línea del archivo en un objeto Producto.
        Maneja errores en caso de archivo corrupto.
        """
        try:
            datos = linea.strip().split(",")
            return Producto(
                int(datos[0]),
                datos[1],
                int(datos[2]),
                float(datos[3])
            )
        except (ValueError, IndexError):
            return None