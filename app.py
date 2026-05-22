import datetime

def log_event(mensaje):
    hora_actual = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[LOG {hora_actual}] {mensaje}")

def saludar():
    log_event("Iniciando aplicación v2.0")
    idioma = input("Selecciona idioma / Select language (es/en): ").lower()
    nombre = input("Tu nombre / Your name: ").strip()

    if nombre == "":
        print("ERROR! ingresa un nombre valido")
        log_event("Error: nombre vacío")
        return

    if idioma == 'en':
        print(f"Hello, {nombre}! Welcome to version 2.0.")

    else:
        print(f"¡Hola, {nombre}! Bienvenido a la versión 2.0.")
        
    log_event("Aplicación finalizada")

if __name__ == "__main__":
    saludar()
