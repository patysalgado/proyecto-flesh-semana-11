import sqlite3
from producto import Producto

class Inventario:
    def __init__(self):
        self.productos = {}
        self.conexion = sqlite3.connect("inventario.db")
        self.cursor = self.conexion.cursor()
        self.crear_tabla()
        self.cargar_productos()

    def crear_tabla(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id TEXT PRIMARY KEY,
                nombre TEXT,
                cantidad INTEGER,
                precio REAL
            )
        """)
        self.conexion.commit()

    def cargar_productos(self):
        self.cursor.execute("SELECT * FROM productos")
        rows = self.cursor.fetchall()
        for row in rows:
            id_producto, nombre, cantidad, precio = row
            self.productos[id_producto] = Producto(id_producto, nombre, cantidad, precio)

    def agregar_producto(self, producto):
        self.productos[producto.id] = producto
        self.cursor.execute("INSERT OR REPLACE INTO productos VALUES (?, ?, ?, ?)",
                            (producto.id, producto.nombre, producto.cantidad, producto.precio))
        self.conexion.commit()
        print(f"Producto {producto.nombre} agregado.")

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            nombre = self.productos[id_producto].nombre
            del self.productos[id_producto]
            self.cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
            self.conexion.commit()
            print(f"Producto {nombre} eliminado.")
        else:
            print("Producto no encontrado.")

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.productos:
            producto = self.productos[id_producto]
            if cantidad is not None:
                producto.set_cantidad(cantidad)
            if precio is not None:
                producto.set_precio(precio)
            self.cursor.execute("UPDATE productos SET cantidad = ?, precio = ? WHERE id = ?",
                                (producto.cantidad, producto.precio, producto.id))
            self.conexion.commit()
            print(f"Producto {producto.nombre} actualizado.")
        else:
            print("Producto no encontrado.")

    def buscar_producto(self, nombre):
        resultados = [p for p in self.productos.values() if nombre.lower() in p.nombre.lower()]
        if resultados:
            for p in resultados:
                print(p)
        else:
            print("No se encontraron productos con ese nombre.")

    def mostrar_productos(self):
        if self.productos:
            for p in self.productos.values():
                print(p)
        else:
            print("El inventario está vacío.")
