import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime, timezone  # <--- IMPORTANTE: Faltaba esto

# Inicialización
# Asegúrate de que la ruta al JSON sea correcta
try:
    cred = credentials.Certificate('credentials/serviceAccountKey.json')
    firebase_admin.initialize_app(cred)
    db = firestore.client()
    print("✅ Conexión a Firestore establecida correctamente.")
except Exception as e:
    print(f"❌ Error al conectar con Firebase: {e}")

# --- FUNCIONES CRUD ---

def agregar_muestra(nombre, descripcion):
    try:
        datos_muestra = {
            'nombre': nombre,
            'descripcion': descripcion,
            'fecha_registro': datetime.now(timezone.utc),
            'estado': 'pendiente'
        }
        # Corregido el salto de línea y la asignación
        update_time, doc_ref = db.collection('muestras').add(datos_muestra)
        print(f"🟢 Muestra agregada con éxito. ID asignado: {doc_ref.id}")
    except Exception as e:
        print(f"❌ Error al agregar la muestra: {e}")


def leer_muestras():
    print("\n--- Listado de Muestras Registradas ---")
    try:
        docs = db.collection('muestras').order_by('fecha_registro').stream()
        contador = 0

        for doc in docs:
            data = doc.to_dict()
            nombre = data.get('nombre', 'N/A')
            estado = data.get('estado', 'N/A')
            print(f"ID: {doc.id} | Nombre: {nombre} | Estado: {estado}")
            contador += 1

        if contador == 0:
            print("No hay muestras registradas actualmente.")
    except Exception as e:
        print(f"❌ Error al leer las muestras: {e}")


def actualizar_muestra(doc_id, nuevos_datos):
    try:
        doc_ref = db.collection('muestras').document(doc_id)
        doc_ref.update(nuevos_datos)
        print(f"🟡 Muestra {doc_id} actualizada correctamente.")
    except Exception as e:
        print(f"❌ Error al actualizar (¿Seguro que el ID existe?): {e}")


def borrar_muestra(doc_id):
    try:
        doc_ref = db.collection('muestras').document(doc_id)
        doc_ref.delete()
        print(f"🔴 Muestra {doc_id} eliminada definitivamente.")
    except Exception as e:
        print(f"❌ Error al intentar borrar: {e}")

# --- MENÚ DE INTERFAZ ---

def menu():
    while True:
        print("\n" + "=" * 30)
        print("🔬 GESTOR DE LABORATORIO V1")
        print("=" * 30)
        print("1. Agregar nueva muestra")
        print("2. Listar todas las muestras")
        print("3. Cambiar estado a 'procesada'")
        print("4. Borrar una muestra")
        print("5. Salir")

        opcion = input("\nSeleccione una opción (1-5): ")

        if opcion == "1":
            nombre = input("Ingrese el nombre de la muestra: ").strip()
            if not nombre:
                print("⚠️ El nombre no puede estar vacío.")
                continue
            descripcion = input("Ingrese la descripción: ")
            agregar_muestra(nombre, descripcion)

        elif opcion == "2":
            leer_muestras()

        elif opcion == "3":
            leer_muestras()
            doc_id = input("\nCopie y pegue el ID de la muestra a actualizar: ").strip()
            if doc_id:
                actualizar_muestra(doc_id, {'estado': 'procesada'})

        elif opcion == "4":
            leer_muestras()
            doc_id = input("\nCopie y pegue el ID de la muestra a BORRAR: ").strip()
            if doc_id:
                confirmacion = input(f"¿Está seguro de borrar {doc_id}? (s/n): ").lower()
                if confirmacion == 's':
                    borrar_muestra(doc_id)

        elif opcion == "5":
            print("👋 Saliendo del gestor...")
            break
        else:
            print("⚠️ Opción no válida. Intente nuevamente.")

if __name__ == "__main__":
    menu()
