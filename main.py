from package.funciones import *

# Menú interactivo
def mostrar_menu():
    print("\n===== Sistema de Gestión de Supermercado =====")
    print("1. Listar productos")
    print("2. Agregar producto")
    print("3. Buscar producto por nombre")
    print("4. Modificar stock")
    print("5. Eliminar producto")
    print("6. Mostrar productos por categoría")
    print("7. Mostrar estadísticas")
    print("8. Exportar reporte CSV")
    print("9. Guardar y salir")

def main():
   productos = cargar_productos()

   while True:
      mostrar_menu()
      opcion = input("Seleccione una opción: ")

      match opcion:
         case "1":
            listar_productos(productos)
         case "2":
            agregar_producto(productos)
         case "3":
            buscar_producto(productos)
         case "4":
            modificar_stock(productos)
         case "5":
            eliminar_producto(productos)
         case "6":
            mostrar_por_categoria(productos)
         case "7":
            mostrar_estadisticas(productos)
         case "8":
            exportar_csv(productos)
         case "9":
            guardar_productos(productos)
            print("Saliendo del sistema...")
            break
         case _:
            print("Opción inválida. Por favor reintente.")



main()