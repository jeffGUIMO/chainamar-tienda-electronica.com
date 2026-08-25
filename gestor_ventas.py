import json
import os
from datetime import datetime

# Archivos de base de datos
BD_USUARIOS = "usuarios.json"
BD_VENTAS = "historial_ventas.json"

def cargar_datos(archivo_nombre):
    """Carga los datos guardados en un archivo JSON."""
    if not os.path.exists(archivo_nombre):
        return []
    with open(archivo_nombre, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def guardar_datos(archivo_nombre, datos):
    """Guarda los datos actualizados en un archivo JSON."""
    with open(archivo_nombre, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)

# =========================================================
# 1. REGISTRO DE USUARIOS
# =========================================================
def registrar_cliente(nombre, correo):
    usuarios = cargar_datos(BD_USUARIOS)
    
    # Comprobar si el usuario ya existe
    for u in usuarios:
        if u["correo"] == correo:
            print(f"⚠️ El correo {correo} ya está registrado.")
            return u

    nuevo_usuario = {
        "id_cliente": len(usuarios) + 1,
        "nombre": nombre,
        "correo": correo,
        "fecha_registro": datetime.now().strftime("%Y-%m-%d")
    }
    
    usuarios.append(nuevo_usuario)
    guardar_datos(BD_USUARIOS, usuarios)
    print(f"✅ Usuario registrado con éxito: {nombre}")
    return nuevo_usuario

# =========================================================
# 2. PROCESAR COMPRA Y ESTADO DE PAGO
# =========================================================
def registrar_compra(nombre_cliente, productos, total_pagado, pago_confirmado=True):
    ventas = cargar_datos(BD_VENTAS)
    
    nueva_orden = {
        "id_orden": len(ventas) + 1001,
        "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cliente": nombre_cliente,
        "productos": productos,
        "total": f"${total_pagado:.2f}",
        "pago_confirmado": pago_confirmado,
        "estado_pago": "🟢 CONFIRMADO" if pago_confirmado else "🔴 PENDIENTE DE PAGO"
    }
    
    ventas.append(nueva_orden)
    guardar_datos(BD_VENTAS, ventas)
    print(f"🛒 Compra #{nueva_orden['id_orden']} procesada para {nombre_cliente}")

# =========================================================
# DEMOSTRACIÓN DE EJECUCIÓN
# =========================================================
if __name__ == "__main__":
    # 1. Simulamos el registro de un cliente
    cliente = registrar_cliente("Jefferson Guillén", "jefferson@email.com")
    
    # 2. Simulamos compras realizadas por el cliente
    compra_ejemplo = [
        {"producto": "Laptop Gamer RGB", "precio": 1100.00},
        {"producto": "Mouse Inalámbrico", "precio": 35.00}
    ]
    
    # Guardamos la compra con pago Confirmado
    registrar_compra(
        nombre_cliente=cliente["nombre"],
        productos=compra_ejemplo,
        total_pagado=1135.00,
        pago_confirmado=True
    )