import redis

# Conectar a Redis
try:
    r = redis.Redis(host='localhost', port=6379, decode_responses=True)
    r.ping()
    print("✓ Conexión exitosa a Redis\n")
except redis.exceptions.ConnectionError:
    print("✗ Error: No se pudo conectar a Redis.")
    print("Asegúrate de que Redis Server esté corriendo en localhost:6379")
    exit(1)

print("="*60)
print("EJERCICIOS DE REDIS EN PYTHON")
print("="*60)

# ============================================================
# Ejercicio 1: El Objeto Usuario (Hashes)
# ============================================================
print("\n--- EJERCICIO 1: El Objeto Usuario (Hashes) ---\n")

# 1. Usar HSET para guardar los datos del usuario
r.hset("usuario:1", "nombre", "José")
r.hset("usuario:1", "edad", 20)
r.hset("usuario:1", "ciudad", "Bogotá")

# Alternativa: Usar HSET con mapping (más eficiente)
# r.hset("usuario:1", mapping={"nombre": "José", "edad": 20, "ciudad": "Bogotá"})

print("Datos guardados en usuario:1")

# 2. Usar HGETALL para recuperar el usuario completo
usuario = r.hgetall("usuario:1")

# 3. Imprimir el resultado
print(f"Usuario completo: {usuario}")

# ============================================================
# Ejercicio 2: Lista de Tareas (Lists)
# ============================================================
print("\n--- EJERCICIO 2: Lista de Tareas (Lists) ---\n")

# 1. Usar LPUSH para agregar las tareas
r.lpush("tareas", "estudiar")
r.lpush("tareas", "comer")
r.lpush("tareas", "dormir")

print("Tareas agregadas a la lista")

# 2. Usar LRANGE para obtener la lista completa
tareas = r.lrange("tareas", 0, -1)

# 3. Imprimir el resultado
print(f"Lista de tareas: {tareas}")

# ============================================================
# Ejercicio 3: Lista de Amigos (Conjuntos)
# ============================================================
print("\n--- EJERCICIO 3: Lista de Amigos (Conjuntos) ---\n")

# 1. Usar SADD para agregar los nombres (Ana aparece dos veces)
r.sadd("amigos", "Ana")
r.sadd("amigos", "Luis")
r.sadd("amigos", "Ana")  # Duplicado intencional

print("Amigos agregados al conjunto")

# 2. Usar SMEMBERS para mostrar todos los miembros
amigos = r.smembers("amigos")

# 3. Imprimir el resultado (observar que no hay duplicados)
print(f"Lista de amigos: {amigos}")
print(f"Nota: 'Ana' solo aparece una vez aunque se agregó dos veces (los conjuntos no permiten duplicados)")

# 4. Usar SISMEMBER para verificar si "Luis" existe
existe_luis = r.sismember("amigos", "Luis")
print(f"¿Existe 'Luis' en el conjunto?: {existe_luis}")

# ============================================================
# Ejercicio 4: Ranking de Puntuaciones (Conjuntos Ordenados)
# ============================================================
print("\n--- EJERCICIO 4: Ranking de Puntuaciones (Conjuntos Ordenados) ---\n")

# 1. Usar ZADD para agregar los miembros con sus puntuaciones
r.zadd("ranking", {"Ana": 100, "Luis": 200, "Carlos": 150})

print("Puntuaciones agregadas al ranking")

# 2. Usar ZREVRANGE para mostrar el ranking del más alto al más bajo
# withscores=True para incluir las puntuaciones
ranking = r.zrevrange("ranking", 0, -1, withscores=True)

# 3. Imprimir el resultado
print(f"Ranking completo (de mayor a menor puntuación):")
for i, (nombre, puntuacion) in enumerate(ranking, 1):
    print(f"  {i}. {nombre}: {puntuacion} puntos")

print("\n" + "="*60)
print("EJERCICIOS COMPLETADOS")
print("="*60)

# Limpieza opcional (descomentar si quieres borrar las claves después)
# r.delete("usuario:1", "tareas", "amigos", "ranking")
# print("\nClaves eliminadas de Redis")

