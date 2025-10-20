import redis
import sys

# Conectar a Redis
try:
    r = redis.Redis(host='localhost', port=6379, decode_responses=True)
    r.ping()
    print("✓ Conexión exitosa a Redis\n")
except redis.exceptions.ConnectionError:
    print("✗ Error: No se pudo conectar a Redis.")
    print("Asegúrate de que Redis Server esté corriendo")
    sys.exit(1)

# ============================================================
# SISTEMA CRUD DE PRODUCTOS
# ============================================================

def mostrar_menu():
    """Muestra el menú principal"""
    print("\n" + "="*60)
    print("SISTEMA CRUD DE PRODUCTOS CON REDIS")
    print("="*60)
    print("1. Crear producto")
    print("2. Leer producto")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Listar todos los productos")
    print("6. Salir")
    print("="*60)

def crear_producto():
    """Crear un nuevo producto (CREATE)"""
    print("\n--- CREAR PRODUCTO ---")
    
    id_producto = input("ID del producto: ").strip()
    if not id_producto:
        print("❌ El ID no puede estar vacío")
        return
    
    # Verificar si ya existe
    if r.exists(f"producto:{id_producto}"):
        print(f"❌ El producto con ID '{id_producto}' ya existe")
        return
    
    nombre = input("Nombre del producto: ").strip()
    precio = input("Precio: ").strip()
    cantidad = input("Cantidad en stock: ").strip()
    categoria = input("Categoría: ").strip()
    
    # Guardar en Redis usando HSET
    r.hset(f"producto:{id_producto}", mapping={
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad,
        "categoria": categoria
    })
    
    print(f"✓ Producto '{nombre}' creado exitosamente con ID: {id_producto}")

def leer_producto():
    """Leer/mostrar un producto (READ)"""
    print("\n--- LEER PRODUCTO ---")
    
    id_producto = input("ID del producto a buscar: ").strip()
    
    # Verificar si existe
    if not r.exists(f"producto:{id_producto}"):
        print(f"❌ No existe un producto con ID '{id_producto}'")
        return
    
    # Obtener el producto con HGETALL
    producto = r.hgetall(f"producto:{id_producto}")
    
    print(f"\n📦 Producto ID: {id_producto}")
    print(f"   Nombre: {producto.get('nombre', 'N/A')}")
    print(f"   Precio: ${producto.get('precio', 'N/A')}")
    print(f"   Cantidad: {producto.get('cantidad', 'N/A')} unidades")
    print(f"   Categoría: {producto.get('categoria', 'N/A')}")

def actualizar_producto():
    """Actualizar un producto existente (UPDATE)"""
    print("\n--- ACTUALIZAR PRODUCTO ---")
    
    id_producto = input("ID del producto a actualizar: ").strip()
    
    # Verificar si existe
    if not r.exists(f"producto:{id_producto}"):
        print(f"❌ No existe un producto con ID '{id_producto}'")
        return
    
    # Mostrar datos actuales
    producto_actual = r.hgetall(f"producto:{id_producto}")
    print(f"\nDatos actuales del producto '{id_producto}':")
    print(f"   Nombre: {producto_actual.get('nombre', 'N/A')}")
    print(f"   Precio: ${producto_actual.get('precio', 'N/A')}")
    print(f"   Cantidad: {producto_actual.get('cantidad', 'N/A')}")
    print(f"   Categoría: {producto_actual.get('categoria', 'N/A')}")
    
    print("\n(Presiona Enter para mantener el valor actual)")
    
    # Solicitar nuevos valores
    nombre = input(f"Nuevo nombre [{producto_actual.get('nombre')}]: ").strip()
    precio = input(f"Nuevo precio [{producto_actual.get('precio')}]: ").strip()
    cantidad = input(f"Nueva cantidad [{producto_actual.get('cantidad')}]: ").strip()
    categoria = input(f"Nueva categoría [{producto_actual.get('categoria')}]: ").strip()
    
    # Actualizar solo los campos que se modificaron
    if nombre:
        r.hset(f"producto:{id_producto}", "nombre", nombre)
    if precio:
        r.hset(f"producto:{id_producto}", "precio", precio)
    if cantidad:
        r.hset(f"producto:{id_producto}", "cantidad", cantidad)
    if categoria:
        r.hset(f"producto:{id_producto}", "categoria", categoria)
    
    print(f"✓ Producto '{id_producto}' actualizado exitosamente")

def eliminar_producto():
    """Eliminar un producto (DELETE)"""
    print("\n--- ELIMINAR PRODUCTO ---")
    
    id_producto = input("ID del producto a eliminar: ").strip()
    
    # Verificar si existe
    if not r.exists(f"producto:{id_producto}"):
        print(f"❌ No existe un producto con ID '{id_producto}'")
        return
    
    # Mostrar el producto antes de eliminar
    producto = r.hgetall(f"producto:{id_producto}")
    print(f"\nProducto a eliminar:")
    print(f"   ID: {id_producto}")
    print(f"   Nombre: {producto.get('nombre', 'N/A')}")
    
    confirmacion = input("\n¿Estás seguro de eliminar este producto? (s/n): ").strip().lower()
    
    if confirmacion == 's':
        # Eliminar con DELETE
        r.delete(f"producto:{id_producto}")
        print(f"✓ Producto '{id_producto}' eliminado exitosamente")
    else:
        print("❌ Eliminación cancelada")

def listar_productos():
    """Listar todos los productos"""
    print("\n--- LISTA DE TODOS LOS PRODUCTOS ---")
    
    # Buscar todas las claves que empiecen con "producto:"
    claves = r.keys("producto:*")
    
    if not claves:
        print("No hay productos registrados")
        return
    
    print(f"\nTotal de productos: {len(claves)}\n")
    
    for clave in claves:
        # Extraer el ID del producto
        id_producto = clave.split(":")[1]
        producto = r.hgetall(clave)
        
        print(f"📦 ID: {id_producto}")
        print(f"   Nombre: {producto.get('nombre', 'N/A')}")
        print(f"   Precio: ${producto.get('precio', 'N/A')}")
        print(f"   Cantidad: {producto.get('cantidad', 'N/A')} unidades")
        print(f"   Categoría: {producto.get('categoria', 'N/A')}")
        print("-" * 60)

def main():
    """Función principal"""
    while True:
        mostrar_menu()
        opcion = input("\nSelecciona una opción (1-6): ").strip()
        
        if opcion == "1":
            crear_producto()
        elif opcion == "2":
            leer_producto()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            listar_productos()
        elif opcion == "6":
            print("\n¡Hasta luego! 👋")
            sys.exit(0)
        else:
            print("❌ Opción inválida. Por favor selecciona una opción del 1 al 6")

if __name__ == "__main__":
    main()

