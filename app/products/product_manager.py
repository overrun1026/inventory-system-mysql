
#clase enfocada a administrar los productos

from app.database.db import get_connection

class ProductManager:

    def __init__(self):
        pass
#__________________________________________________________________________________________________________________#
#_________________________________________________AGREGAR PRODUCTOS_________________________________________________
    
    def agregar_producto(self):

        codigo = input("Código: ")
        nombre = input("Nombre: ")
        descripcion = input("Descripción: ")
        categoria = input("Categoría: ")
        proveedor = input("Proveedor: ")
        precio_de_compra = float(input("Precio de compra: "))
        precio_de_venta = float(input("Precio de venta: "))
        stock = int(input("Stock: "))
        stock_minimo = int(input("Stock mínimo: "))
        estado = input("Estado (1 activo / 0 inactivo): ")

        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO products (
            codigo, nombre, descripcion, categoria, proveedor,
            precio_compra, precio_venta, stock, stock_minimo, estado
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        valores = (
            codigo,
            nombre,
            descripcion,
            categoria,
            proveedor,
            precio_de_compra,
            precio_de_venta,
            stock,
            stock_minimo,
            estado
        )

        cursor.execute(sql, valores)
        conn.commit()

        cursor.close()
        conn.close()

        print("Producto agregado correctamente en MySQL ✔")
#__________________________________________________________________________________________________________________#
#_________________________________________________LISTAR PRODUCTOS_________________________________________________#
    def listar_productos(self):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM products")
        productos = cursor.fetchall()

        if len(productos) == 0:
            print("No hay productos registrados")
            return

        for producto in productos:
            print("\n--- PRODUCTO ---")
            print("Código:", producto[0])
            print("Nombre:", producto[1])
            print("Descripción:", producto[2])
            print("Categoría:", producto[3])
            print("Proveedor:", producto[4])
            print("Precio compra:", producto[5])
            print("Precio venta:", producto[6])
            print("Stock:", producto[7])
            print("Stock mínimo:", producto[8])
            print("Estado:", producto[9])

        cursor.close()
        conn.close()
#__________________________________________________________________________________________________________________#
#_________________________________________________EDITAR PRODUCTOS_________________________________________________#

    def editar_producto(self):

        busqueda_codigo = input("Código: ")

        conn = get_connection()
        cursor = conn.cursor()

        # Buscar el producto
        cursor.execute(
            "SELECT * FROM products WHERE codigo = %s",
            (busqueda_codigo,)
        )

        producto = cursor.fetchone()

        if producto is None:
            print("Producto no encontrado")
            cursor.close()
            conn.close()
            return

        print("Producto encontrado")
        print("Escoge la opción que deseas editar con un número:")
        print("1 - código")
        print("2 - nombre")
        print("3 - descripción")
        print("4 - categoría")
        print("5 - proveedor")
        print("6 - precio de compra")
        print("7 - precio de venta")
        print("8 - stock")
        print("9 - stock mínimo")
        print("10 - estado")

        opcion = input("Opción: ")

        if opcion == "1":
            nuevo_valor = input("Nuevo código: ")
            cursor.execute(
                "UPDATE products SET codigo = %s WHERE codigo = %s",
                (nuevo_valor, busqueda_codigo)
            )

        elif opcion == "2":
            nuevo_valor = input("Nuevo nombre: ")
            cursor.execute(
                "UPDATE products SET nombre = %s WHERE codigo = %s",
                (nuevo_valor, busqueda_codigo)
            )

        elif opcion == "3":
            nuevo_valor = input("Nueva descripción: ")
            cursor.execute(
                "UPDATE products SET descripcion = %s WHERE codigo = %s",
                (nuevo_valor, busqueda_codigo)
            )

        elif opcion == "4":
            nuevo_valor = input("Nueva categoría: ")
            cursor.execute(
                "UPDATE products SET categoria = %s WHERE codigo = %s",
                (nuevo_valor, busqueda_codigo)
            )

        elif opcion == "5":
            nuevo_valor = input("Nuevo proveedor: ")
            cursor.execute(
                "UPDATE products SET proveedor = %s WHERE codigo = %s",
                (nuevo_valor, busqueda_codigo)
            )

        elif opcion == "6":
            nuevo_valor = float(input("Nuevo precio de compra: "))
            cursor.execute(
                "UPDATE products SET precio_compra = %s WHERE codigo = %s",
                (nuevo_valor, busqueda_codigo)
            )

        elif opcion == "7":
            nuevo_valor = float(input("Nuevo precio de venta: "))
            cursor.execute(
                "UPDATE products SET precio_venta = %s WHERE codigo = %s",
                (nuevo_valor, busqueda_codigo)
            )

        elif opcion == "8":
            nuevo_valor = int(input("Nuevo stock: "))
            cursor.execute(
                "UPDATE products SET stock = %s WHERE codigo = %s",
                (nuevo_valor, busqueda_codigo)
            )

        elif opcion == "9":
            nuevo_valor = int(input("Nuevo stock mínimo: "))
            cursor.execute(
                "UPDATE products SET stock_minimo = %s WHERE codigo = %s",
                (nuevo_valor, busqueda_codigo)
            )

        elif opcion == "10":
            nuevo_valor = input("Nuevo estado (1 = Activo, 0 = Inactivo): ")
            cursor.execute(
                "UPDATE products SET estado = %s WHERE codigo = %s",
                (nuevo_valor, busqueda_codigo)
            )

        else:
            print("Opción inválida")
            cursor.close()
            conn.close()
            return

        conn.commit()

        print("Producto actualizado correctamente ✔")

        cursor.close()
        conn.close()
    
#____________________________________________________________________________________________________________________#
#_________________________________________________ELIMINAR PRODUCTOS_________________________________________________#


    def eliminar_producto(self):

        busqueda_codigo = input("Código: ")

        conn = get_connection()
        cursor = conn.cursor()

        # Buscar el producto
        cursor.execute(
            "SELECT * FROM products WHERE codigo = %s",
            (busqueda_codigo,)
        )

        producto = cursor.fetchone()

        if producto is None:
            print("Producto no encontrado")
            cursor.close()
            conn.close()
            return

        print(f"Producto '{producto[1]}' encontrado.")
        opcion = input("¿Desea eliminarlo? (1 = Sí, 2 = No): ")

        if opcion == "1":

            cursor.execute(
                "DELETE FROM products WHERE codigo = %s", #Recomendable pasar el dato aparte para evitar SqlInjection
                (busqueda_codigo,)
            )

            conn.commit()

            print("Producto eliminado correctamente ✔")

        elif opcion == "2":
            print("Operación cancelada.")

        else:
            print("Opción inválida.")

        cursor.close()
        conn.close()

#____________________________________________________________________________________________________________________
#_________________________________________________BUSCAR PRODUCTOS___________________________________________________
    def buscar_producto(self):
        busqueda_codigo = input("Código: ")

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM products WHERE codigo = %s",
            (busqueda_codigo,)
        )

        producto=cursor.fetchone()

        if producto is None:
            print("Producto no encontrado")
            cursor.close()
            conn.close()
            return
        
        print(f"Producto {producto[1]} encontrado")

        print("\n--- PRODUCTO ---")
        print("Código:", producto[0])
        print("Nombre:", producto[1])
        print("Descripción:", producto[2])
        print("Categoría:", producto[3])
        print("Proveedor:", producto[4])
        print("Precio compra:", producto[5])
        print("Precio venta:", producto[6])
        print("Stock:", producto[7])
        print("Stock mínimo:", producto[8])
        print("Estado:", producto[9])

        cursor.close()
        conn.close()














    