import os
import logging

# Configurar el nivel y formato de logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')

def validar_pago(monto: float) -> None:
    """Valida que el monto no exceda el límite permitido."""
    if monto > 1000:
        raise ValueError("Monto muy alto: excede el límite permitido.")

def conectar_bd() -> None:
    """Establece conexión a la base de datos usando variables de entorno."""
    db_user = os.getenv("DB_USER")
    db_pass = os.getenv("DB_PASS")
    
    if not db_user or not db_pass:
        raise EnvironmentError("Faltan credenciales de base de datos en las variables de entorno.")
        
    logging.info(f"Conectado a db con el usuario: {db_user}")

def cobrar_tarjeta(usuario: str, tarjeta_id: str) -> None:
    """Simula el cobro a la tarjeta del usuario."""
    logging.info(f"Cobrando tarjeta de {usuario} (ID: {tarjeta_id})")

def enviar_correo(usuario: str, monto: float) -> None:
    """Envía un correo notificando el pago."""
    logging.info(f"Enviando correo a {usuario} sobre pago de {monto}")

def procesar_transaccion(monto: float, usuario: str, tarjeta_id: str) -> bool:
    """Coordina el flujo completo de la transacción aplicando SRP y manejo de errores."""
    logging.info(f"Iniciando el pago de {monto}")
    
    try:
        validar_pago(monto)
        conectar_bd()
        cobrar_tarjeta(usuario, tarjeta_id)
        enviar_correo(usuario, monto)
        return True
    except ValueError as e:
        logging.error(f"Error de validación: {e}")
        return False
    except EnvironmentError as e:
        logging.error(f"Error de configuración/entorno: {e}")
        return False
    except Exception as e:
        logging.error(f"Error inesperado en la transacción: {e}")
        return False

if __name__ == "__main__":
    # Simulación para la prueba de ejecución (puedes configurar tus env vars en un archivo .env)
    os.environ.setdefault("DB_USER", "admin")
    os.environ.setdefault("DB_PASS", "supersecreto123")
    
    procesar_transaccion(500.0, "Juan", "123")