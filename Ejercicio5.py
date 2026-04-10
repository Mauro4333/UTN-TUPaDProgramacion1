# 1 Descripción del Escenario
# Vas a desarrollar un simulador de batalla por turnos en Python. El programa enfrentará a un
# usuario (Gladiador) contra un oponente controlado por la computadora (Enemigo). El
# objetivo es reducir los puntos de vida del oponente a cero antes de que él lo haga contigo.
# Este ejercicio evalúa el uso de variables (int, float, string, boolean), estructuras de
# control (if/elif/else), ciclos (while y for) y validación de datos estricta.

# 2 Requerimientos Técnicos

# A Tipos de Datos
# Debes utilizar obligatoriamente los siguientes tipos de datos para las variables del juego:
# String Para el nombre del jugador
# Int Para los Puntos de Vida (HP) y cantidad de pociones
# Float Para el cálculo del daño (ej un golpe crítico multiplica el ataque por 1.5)
# Boolean Para controlar si el juego sigue activo o quién tiene el turno

# B Reglas de Validación (Importante)
# No está permitido usar bloques try / except
# Para validar texto debes usar el método .isalpha() dentro de un ciclo while
# Para validar números debes usar el método .isdigit() dentro de un ciclo while

# 3 Flujo del Programa

# Paso 1 Configuración del Personaje
# El programa inicia pidiendo el nombre del Gladiador
# Validación El nombre solo puede contener letras. Si el usuario ingresa números,
# símbolos o lo deja vacío, el programa debe decir "Error Solo se permiten letras"
# y volver a preguntar hasta que sea válido

# Paso 2 Inicialización de Estadísticas
# El programa debe definir las variables iniciales (sin preguntar al usuario)
# Vida del Gladiador 100
# Vida del Enemigo 100
# Pociones de Vida 3
# Daño base Ataque Pesado 15
# Daño base del enemigo 12
# Turno Gladiador True

# Paso 3 El Ciclo de Combate
# El juego entra en un ciclo que se repite mientras ambos combatientes tengan más de 0 puntos de vida

# Turno del Jugador
# Muestra la vida actual de ambos y las pociones restantes
# Luego ofrece un menú con 3 opciones
# 1 Ataque Pesado
# 2 Ráfaga Veloz
# 3 Curar

# Validación del Menú
# Verificar que lo ingresado sea un número con .isdigit()
# Verificar que el número sea 1 2 o 3
# Si falla alguna validación mostrar error y volver a pedir

# Acción A Ataque Pesado
# Calcula el daño final
# Si la vida del enemigo es menor a 20 puntos se hace golpe crítico (daño * 1.5)
# Resta el daño a la vida del enemigo
# Mostrar mensaje con el daño realizado

# Acción B Ráfaga Veloz
# Usar un for que se repita 3 veces
# En cada repetición restar 5 de vida al enemigo
# Mostrar mensaje "Golpe conectado por 5 de daño"

# Acción C Curar
# Si tienes pociones mayor a 0 sumas 30 de vida y restas 1 poción
# Si no tienes pociones mostrar "No quedan pociones" y pierdes el turno

# Turno del Enemigo
# Después de tu acción el enemigo ataca automáticamente
# Resta 12 de vida al jugador
# Mostrar mensaje de daño recibido

# Paso 4 Fin del Juego
# Si vida_jugador > 0 mostrar "VICTORIA Nombre ha ganado la batalla"
# Si vida_jugador <= 0 mostrar "DERROTA Has caído en combate"
vida_jugador = 100
vida_enemigo = 100
pociones = 3
daño_pesado = 15
daño_enemigo = 12
turno_jugador = True

print(" BIENVENIDO A LA ARENA ")

nombre = input("Nombre del gladiador ").strip()
while nombre == "" or nombre.isalpha() == False:
    print("Error: solo se permiten letras")
    nombre = input("Nombre del gladiador: ").strip()

print(" INICIO DEL COMBATE ")

while vida_jugador > 0 and vida_enemigo > 0:
    print(f"{nombre} (HP {vida_jugador}) vs enemigo (HP {vida_enemigo})  pociones {pociones}")
    
    opcion = input("""Elige una accion
1. Ataque pesado
2. Rafaga veloz
3. Curar
Opcion: """).strip()

    while opcion.isdigit() == False or int(opcion) < 1 or int(opcion) > 3:
        print("ingrese un numero valido")
        opcion = input("Opcion ").strip()

    opcion = int(opcion)

    if opcion == 1:
        if vida_enemigo < 20:
            daño = daño_pesado * 1.5
        else:
            daño = daño_pesado
        vida_enemigo -= daño
        print(f"Atacaste al enemigo por {daño} de daño")

    elif opcion == 2:
        print("Inicias una rafaga de golpes")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")

    elif opcion == 3:
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Te curaste 30 de vida")
        else:
            print("No quedan pociones")

    if vida_enemigo > 0:
        vida_jugador -= daño_enemigo
        print(f"El enemigo te ataco por {daño_enemigo} de daño")

    print(" NUEVO TURNO ")

if vida_jugador > 0:
    print(f"VICTORIA {nombre} ha ganado la batalla")
else:
    print("DERROTA Has caido en combate")