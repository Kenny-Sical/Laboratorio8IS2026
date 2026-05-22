import datetime

#FEATURE FLAGS
FEATURE_FLAGS = {
    "enable_logging": False,      # Falso = v1.0, Verdadero = v2.0
    "enable_bilingual": False     # Falso = v1.0, Verdadero = v2.0
}

def log_event(mensaje):
    if FEATURE_FLAGS.get("enable_logging"):
        hora_actual = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[LOG {hora_actual}] {mensaje}")

def saludar():
    log_event("Iniciando aplicación")
    
    if FEATURE_FLAGS.get("enable_bilingual"):
        idioma = input("Selecciona idioma / Select language (es/en): ").lower()
        nombre = input("Tu nombre / Your name: ")
        
        if idioma == 'en':
            print(f"Hello, {nombre}! Welcome.")
        else:
            print(f"¡Hola, {nombre}! Bienvenido.")
    else:
        nombre = input("¿Cuál es tu nombre? ")
        print(f"¡Hola, {nombre}! Bienvenido.")
        
    log_event("Aplicación finalizada")

if __name__ == "__main__":
    saludar()