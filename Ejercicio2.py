#Ejercicio 2 — “Acceso al Campus y Menú Seguro”
#Objetivo: Login con intentos + menú de acciones con validación estricta.
#Requisitos
#1. Definir credenciales fijas en el código:
#usuario correcto: "alumno"
#clave correcta: "python123"
# 2 Permitir máximo 3 intentos para ingresar usuario y clave.
#3 Si falla 3 veces: mostrar “Cuenta bloqueada” y terminar.
#4 Si ingresa bien: mostrar un menú repetitivo (usar while) hasta elegir salir:
#-1 Ver estado de inscripción (mostrar “Inscripto”)
#-2 Cambiar clave (pedir nueva clave y confirmación; deben coincidir)
#-3 Mostrar mensaje motivacional (1 frase)
#-4 Salir
#5 Validación del menú:
#-Debe ser número (.isdigit())
#-Debe estar entre 1 y 4
#Cambio de clave
#La nueva clave debe tener mínimo 6 caracteres (validar con len()), si no, rechazar.
usuario_correcto = "alumno"
clave_correcta = "python123"
intentos_maximos_usuario = 3
intentos_maximos_clave = 3

usuario = input("Ingrese su usuario").lower().strip()
while usuario != usuario_correcto:
    intentos_maximos_usuario -= 1
    print(f"Incorrecto le quedan {intentos_maximos_usuario} intentos")
    if intentos_maximos_usuario == 0:
        print("Cuenta bloqueada")
        break
    usuario = input("Ingrese su usuario: ").lower().strip()

if usuario == usuario_correcto:
    clave = input("Ingrese su clave: ").lower().strip()
    while clave != clave_correcta:
        intentos_maximos_clave -= 1
        print(f"Incorrecto, le quedan {intentos_maximos_clave} intentos")
        if intentos_maximos_clave == 0:
            print("Cuenta Bloqueada")
            break
        clave = input("Ingrese su clave").lower().strip()

if usuario == usuario_correcto and clave == clave_correcta:
    while True:
        print("""
    Menu
    1 Ver estado de inscripción
    2 Cambiar clave
    3 Mostrar mensaje motivacional
    4 Salir
    """)
        menu = input("Ingrese una opcion (1-4): ")
        if not menu.isdigit():
            print("Debe ingresar un numero")
            continue
        menu = int(menu)
        if menu < 1 or menu > 4:
            print("Debe ser un numero entre 1 y 4")
            continue
        match menu:
            case 1:
                print("Usted esta Inscripto")
            case 2:
                verificacion = input("Ingrese su clave actual para verificar: ").lower().strip()
                while verificacion != clave_correcta:
                    verificacion = input("Incorrecto, ingrese su clave actual para verificar: ").lower().strip()
                nueva_clave = input("Ingrese su nueva clave: ").strip()
                while len(nueva_clave) < 6:
                    nueva_clave = input("La clave debe tener al menos 6 caracteres: ").strip()
                confirmacion = input("Confirme su nueva clave: ").strip()
                while confirmacion != nueva_clave:
                    confirmacion = input("Las claves no coinciden, confirme nuevamente: ").strip()
                clave_correcta = nueva_clave
                print("Clave cambiada correctamente")
            case 3:
                print("Cada pequeño paso que das hoy te acerca a la vida que realmente querés construir.")
            case 4:
                print("Se esta cerrando el programa")
                break