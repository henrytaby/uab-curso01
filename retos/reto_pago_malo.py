# Archivo: /opt/workspace/curso01/retos/reto_pagos_malo.py (NO COPIAR PARA PRODUCCIÓN)
def hacer_transaccion(d, u, p):
    print("iniciando el pago de " + str(d))
    
    # Valida el pago (Regla de negocio)
    if d > 1000:
        print("Monto muy alto")
        return False
    else:
        # Se conecta a BD (Peligro: Hardcoded)
        db_user = "admin"
        db_pass = "supersecreto123"
        print("Conectado a db con " + db_user)
        
        # Simula hacer el cargo
        print("Cobrando tarjeta de " + u)
        
        # Manda un correo
        print("Enviando correo a " + u + " sobre pago de " + str(d))
        return True

# Bloque para probar la ejecución
hacer_transaccion(500, "Juan", "123")