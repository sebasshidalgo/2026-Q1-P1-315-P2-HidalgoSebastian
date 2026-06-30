import json

ARCHIVO_JSON = "productos.json"
ARCHIVO_CSV = "reporte_productos.csv"


# Lectura Json
def cargar_productos():
    try:
        with open(ARCHIVO_JSON, "r") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []

# Escritura Json
def guardar_productos(productos):
    with open(ARCHIVO_JSON, "w") as archivo:
        json.dump(productos, archivo, indent= 4, ensure_ascii= False)
    print("Cambios guardados correctamente.")



# 1. Listar productos
def listar_productos(productos):
    if len(productos) == 0:
        print("No existen registros.")
    else:
        print("\n Listado de productos:")
        for producto in productos:
            print(f"ID: {producto['id']} | Nombre: {producto ['nombre']}")
            print(f"Categoría: {producto['categoria']}")
            print(f"Precio: {producto['precio']:.2f}")
            print(f"Stock disponible: {producto['stock']}")
            print("-" * 40)



# 2. Agregar productos
def agregar_producto(productos):
    while True:
        try:
            nuevo_id = int(input("Ingrese el ID del producto que desea agregar: "))
            if nuevo_id < 0:
                print("El campo ID no puede ser negativo. Por favor reintente.")
            else:
                break
        except ValueError:
            print("Debe ingresar un número entero. Por favor reintente.")

    for producto in productos:
        if producto["id"] == nuevo_id:
            print("Ya existe un producto con ese ID. Intente con un nuevo código.")
            return

    nombre = input("Ingrese el nombre: ").strip()
    while nombre == "":
        print("El campo nombre no puede estar vacío. Por favor reintente.")
        nombre = input("Ingrese el nombre: ").strip()


    categoria = input("Ingrese la categoría: ").strip()
    while categoria == "":
        print("El campo categoría no puede estar vacío. Por favor reintente.")
        categoria = input("Ingrese la categoría: ").strip()


    while True:
        try:
            precio = float(input("Ingrese el precio: "))
            if precio <= 0:
                print("El campo precio no puede ser negativo/cero. Por favor reintente.")
            else:
                break
        except ValueError:
            print("Debe ingresar un número válido.")

    while True:
        try:
            stock = int(input("Ingrese el stock: "))
            if stock < 0:
                print("El campo stock no puede ser negativo. Por favor reintente.")
            else:
                break
        except ValueError:
            print("Debe ingresar un número entero. Por favor reintente.")

    nuevo_producto = {
        "id": nuevo_id,
        "nombre": nombre,
        "categoria": categoria,
        "precio": precio,
        "stock": stock,
    }

    productos.append(nuevo_producto)

    print("Producto agregado correctamente!")


# 3. Buscar producto
def buscar_producto(productos):
    texto = input("Ingrese el nombre del producto a buscar: ").strip()
    while texto == "":
        print("El campo búsqueda no puede estár vacío. Por favor reintente.")
        texto = input("Ingrese el nombre del producto a buscar: ").strip()
    texto = texto.lower()

    encontrados = 0
    for producto in productos:
        if texto in producto["nombre"].lower():
            print(f"ID: {producto['id']} | Nombre: {producto['nombre']} | Precio: {producto['precio']} | Stock: {producto['stock']}")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No se encontraron productos. Por favor reintente.")


# 4. Modificar stock
def modificar_stock(productos):
    while True:
        try:
            id_buscado = int(input("Ingrese el ID del producto a modificar: "))
            break
        except ValueError:
            print("Debe ingresar un ID válido.")

    for producto in productos:
        if producto["id"] == id_buscado:
            print(f"'{producto['nombre']}' tiene {producto['stock']} unidades de stock disponible.")
            while True:
                try:
                    nuevo_stock = int(input("Ingrese el nuevo stock: "))
                    if nuevo_stock < 0:
                        print("El campo stock no puede ser negativo. Por favor reintente.")
                    else:
                        producto["stock"] = nuevo_stock
                        break
                except ValueError:
                    print("Debe ingrear un número entero válido. Por favor reintente.")
            print("Stock modificado correctamente.")
            return
    print("No se encontró el producto indicado. Por favor reintente.")


# 5. Eliminar producto
def eliminar_producto(productos):
    while True:
        try:
            id_buscado = int(input("Ingrese el ID del producto a eliminar: "))
            break
        except ValueError:
            print("Debe ingresar un ID válido. Por favor reintente.")

    for producto in productos:
        if producto["id"] == id_buscado:
            productos.remove(producto)
            print("Producto eliminado satisfactoriamente.")
            return
    print("No se encontró el producto. Por favor reintente.")


# 6. Mostrar producto por categoría
def mostrar_por_categoria(productos):
    categoria = input("Ingrese la categoría a bucar: ").strip()
    while categoria == "":
        print("El campo categoría no puede estar vacío. Por favor reintente.")
        categoria = input("Ingrese la categoría a bucar: ").strip()
    categoria = categoria.lower()

    encontrados = 0
    for producto in productos:
        if producto["categoria"].lower() == categoria:
            print(f"ID: {producto['id']} | {producto['nombre']} | {producto['precio']:.2f}")
            encontrados = encontrados + 1

    if encontrados == 0:
        print("No hay productos registrados en la categoría indicada.")


# 7. Mostrar estadísticas
def mostrar_estadisticas(productos):
    if len(productos) == 0:
        print("No hay productos registrados en la base. Intente agregándolos.")
        return

    cantidad = len(productos)

    # Total de stock e inventario
    total_stock = 0
    valor_inventario = 0
    for producto in productos:
        total_stock = total_stock + producto["stock"]
        valor_inventario = valor_inventario + producto["precio"] * producto["stock"]

    # Producto más caro y más barato
    mas_caro = max(productos, key=lambda p: p["precio"])
    mas_barato = min(productos, key=lambda p: p["precio"])

    # Productos por categoría
    por_categoria = {}
    for producto in productos:
        cat = producto["categoria"]
        if cat in por_categoria:
            por_categoria[cat] = por_categoria[cat] + 1
        else:
            por_categoria[cat] = 1

    print("\nReporte de estadísticas:")
    print(f"Cantidad de productos: {cantidad}")
    print(f"Total de unidades en stock: {total_stock}")
    print(f"Valor total del inventario: {valor_inventario}")
    print(f"Producto más caro: {mas_caro['nombre']} (${mas_caro['precio']})")
    print(f"Producto más barato: {mas_barato['nombre']} (${mas_barato['precio']})")
    print("\nProductos por categoría")
    for cat in por_categoria:
        print(f"{cat}: {por_categoria[cat]}")



# 8. Exportar reporte CSV
def exportar_csv(productos):
    if len(productos) == 0:
        print("No hay productos registrados en la base. Intente agregándolos.")
        return
    with open(ARCHIVO_CSV, "w", newline="") as archivo:
        archivo.write("id, nombre, categoria, precio, stock\n")

        for producto in productos:
            archivo.write(f"{producto["id"]}, {producto["nombre"]}, {producto["categoria"]}, {producto["precio"]}, {producto["stock"]}\n")
    print(f"Reporte exportado a: '{ARCHIVO_CSV}'.")