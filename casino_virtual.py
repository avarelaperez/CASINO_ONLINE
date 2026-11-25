# Norma 1
# Programa casino_virtual
# Casino virtual con tres juegos: Blackjack, Ruleta y Tragaperras
# Realizado por: <grupo: Gonzalo Jaspe, Gonzalo Iglesias, Mateo Rocha, Pablo García y Älvaro Varela>
# Código de uso académico
# Fecha: 2026/11/04

# Norma 2
# Bibliotecas

# Definiciones 
NOMBRE_CASINO = "CASINO VIRTUAL"
SALDO_INICIAL = 1000.0  
# aunq planteamos un sistema de ingreso de dinero real, o jugar con dinero falso.
OPCION_MAXIMA = 3          
LINEA_DOBLE  = "============================================"
LINEA_SIMPLE = "--------------------------------------------"

# Constantes
NOMBRE_CASINO = "CASINO VIRTUAL"
SALDO_INICIAL = 1000.0
OPCION_MAXIMA = 3
LINEA_DOBLE = "============================================"
LINEA_SIMPLE = "--------------------------------------------"

# Constantes del Blackjack
RANGOS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
PALOS = ["♠", "♥", "♦", "♣"]
OBJETIVO = 21           # Valor máximo permitido en una mano
PLANTE_CRUPIER = 17     # El crupier pide carta mientras tenga menos de 17
PAGO_BLACKJACK = 1.5    # El blackjack natural paga 3 a 2

# Declaraciones
nombre = ""
saldo = SALDO_INICIAL
opcion = -1
# Variables
nombre = ""                
saldo  = SALDO_INICIAL     
opcion = -1               

# Definiciones de Funciones y Procedimientos

def Rango(n,li,lf):
    if ((n>=li) and (n<=lf)):
        return True
    else:
        return False
# Fin_Rango

# Función Ingresa_Opcion

def Ingresa_Opcion():
   
    texto = input(f"Elige una opción [0-{OPCION_MAXIMA}] : ")
    while not (texto.isdigit() and Rango(int(texto),0,OPCION_MAXIMA)):
        print("Opción incorrecta")
        texto = input(f"Elige una opción [0-{OPCION_MAXIMA}] : ")
    return int(texto)


# Función Pedirac_Nombree

def Pedir_Nombre():
    nom = input("¿Cómo te llamas? : ")
    while nom == "":
        print("El nombre no puede estar vacío")
        nom = input("¿Cómo te llamas? : ")
    return nom

# Procedimiento Mostrar_Cabecera

def Mostrar_Cabecera():
    print(LINEA_DOBLE)
    print(f"{NOMBRE_CASINO:^44}")
    print(LINEA_DOBLE)

#  Mostrar_Bienvenida

def Mostrar_Bienvenida():
    Mostrar_Cabecera()
    print(f"¡Bienvenido! Empiezas con {SALDO_INICIAL:.2f} € de saldo.")

# Procedimiento Mostrar_Lobby

def Mostrar_Lobby(nombre,saldo):
    print()
    Mostrar_Cabecera()
    print(f"  Jugador : {nombre}")
    print(f"  Saldo   : {saldo:.2f} €")
    print(LINEA_SIMPLE)
    print("  JUEGOS DISPONIBLES")
    print("    1. Blackjack")
    print("    2. Ruleta")
    print("    3. Tragaperras")
    print("    0. Salir del casino")
    print(LINEA_DOBLE)

#  Mostrar_Despedida

def Mostrar_Despedida(nombre,saldo):
    print()
    print(LINEA_DOBLE)
    print(f"  ¡Hasta pronto, {nombre}!")
    print(f"  Te vas con {saldo:.2f} €")
    print(LINEA_DOBLE)

# Función Blackjack

def Blackjack(saldo):
    print()
    print("Blackjack: próximamente...")
    return saldo

# Función Ruleta

def Ruleta(saldo):
    print()
    print("Ruleta: próximamente...")
    return saldo

# Función Tragaperras

def Tragaperras(saldo):
    print()
    print("Tragaperras: próximamente...")
    return saldo

# Norma 3
# Inicio
Mostrar_Bienvenida()
nombre = Pedir_Nombre()
while opcion != 0:
    Mostrar_Lobby(nombre,saldo)
    opcion = Ingresa_Opcion()
    if opcion == 1:
        saldo = Blackjack(saldo)
    if opcion == 2:
        saldo = Ruleta(saldo)
    if opcion == 3:
        saldo = Tragaperras(saldo)
Mostrar_Despedida(nombre,saldo)
# Fin

# Crea una baraja francesa de 52 cartas ya barajada
# Retorna una lista de cartas (texto: rango + palo, ejemplo "A♠")
def Crea_Baraja():
    baraja = []
    for palo in PALOS:
        for rango in RANGOS:
            baraja.append(rango + palo)
    random.shuffle(baraja)
    return baraja
# Fin Crea_Baraja


# Función Valor_Carta
# Parámetro formal carta Carta (ejemplo "K♥")
# Retorna el valor: A=11, J/Q/K=10, resto su número
def Valor_Carta(carta):
    rango = carta[:-1]   # Se quita el palo (último carácter)
    if rango == "A":
        return 11
    if rango in ("J", "Q", "K"):
        return 10
    return int(rango)
# Fin Valor_Carta


# Función Valor_Mano
# Suma el valor de una mano. Los ases valen 11 y pasan a valer 1
# si la mano se pasa de 21.
# Parámetro formal mano Lista de cartas
# Retorna el valor total de la mano
def Valor_Mano(mano):
    total = 0
    ases = 0
    for carta in mano:
        total = total + Valor_Carta(carta)
        if carta[:-1] == "A":
            ases = ases + 1
    while total > OBJETIVO and ases > 0:
        total = total - 10   # Un as pasa de valer 11 a valer 1
        ases = ases - 1
    return total
# Fin Valor_Mano


# Función Es_Blackjack
# Un blackjack es una mano de 2 cartas que suma 21
# Parámetro formal mano Lista de cartas
# Retorna True si es blackjack
def Es_Blackjack(mano):
    if (len(mano) == 2) and (Valor_Mano(mano) == OBJETIVO):
        return True
    else:
        return False
# Fin Es_Blackjack


# Procedimiento Mostrar_Mano
# Parámetro formal titulo Texto (Jugador / Crupier)
# Parámetro formal mano Lista de cartas
# Parámetro formal ocultar Si es True se oculta la segunda carta
def Mostrar_Mano(titulo, mano, ocultar=False):
    if ocultar:
        print(f"  {titulo:<8}: {mano[0]} [?]")
    else:
        print(f"  {titulo:<8}: {' '.join(mano)}  (suma {Valor_Mano(mano)})")
# Fin Mostrar_Mano


# Función Pedir_Apuesta
# Pide una apuesta entera entre 1 y el saldo disponible
# Parámetro formal saldo Saldo actual
# Retorna la apuesta válida
def Pedir_Apuesta(saldo):
    maximo = int(saldo)
    texto = input(f"¿Cuánto apuestas? [1-{maximo}] : ")
    while not (texto.isdigit() and Rango(int(texto), 1, maximo)):
        print("Apuesta incorrecta")
        texto = input(f"¿Cuánto apuestas? [1-{maximo}] : ")
    return int(texto)
# Fin Pedir_Apuesta


# Función Pedir_Decision
# Pregunta al jugador si pide carta o se planta
# Retorna "P" (pedir) o "T" (plantarse)
def Pedir_Decision():
    decision = input("¿Pedir carta (P) o plantarte (T)? : ").upper()
    while not (decision == "P" or decision == "T"):
        print("Opción incorrecta")
        decision = input("¿Pedir carta (P) o plantarte (T)? : ").upper()
    return decision
# Fin Pedir_Decision


# Procedimiento Turno_Jugador
# El jugador pide cartas hasta plantarse o llegar/pasarse de 21
# Parámetro formal baraja Lista de cartas disponibles
# Parámetro formal jugador Mano del jugador (se modifica)
# Parámetro formal crupier Mano del crupier (solo para mostrarla)
def Turno_Jugador(baraja, jugador, crupier):
    while Valor_Mano(jugador) < OBJETIVO:
        if Pedir_Decision() == "P":
            jugador.append(baraja.pop())
            print()
            Mostrar_Mano("Crupier", crupier, True)
            Mostrar_Mano("Jugador", jugador)
        else:
            break
# Fin Turno_Jugador


# Procedimiento Turno_Crupier
# El crupier pide carta mientras tenga menos de 17
# Parámetro formal baraja Lista de cartas disponibles
# Parámetro formal crupier Mano del crupier (se modifica)
def Turno_Crupier(baraja, crupier):
    while Valor_Mano(crupier) < PLANTE_CRUPIER:
        crupier.append(baraja.pop())
# Fin Turno_Crupier


# Función Calcula_Ganancia
# Calcula lo que gana (+) o pierde (-) el jugador en la ronda
# Parámetro formal jugador Mano del jugador
# Parámetro formal crupier Mano del crupier
# Parámetro formal apuesta Cantidad apostada
# Retorna la ganancia neta (0 si hay empate)
def Calcula_Ganancia(jugador, crupier, apuesta):
    vj = Valor_Mano(jugador)
    vc = Valor_Mano(crupier)
    if Es_Blackjack(jugador) and Es_Blackjack(crupier):
        return 0
    if Es_Blackjack(jugador):
        return apuesta * PAGO_BLACKJACK
    if Es_Blackjack(crupier):
        return -apuesta
    if vj > OBJETIVO:
        return -apuesta
    if vc > OBJETIVO:
        return apuesta
    if vj > vc:
        return apuesta
    if vj < vc:
        return -apuesta
    return 0
# Fin Calcula_Ganancia


# Procedimiento Mostrar_Resultado
# Parámetro formal jugador Mano del jugador
# Parámetro formal crupier Mano del crupier
# Parámetro formal ganancia Ganancia neta de la ronda
def Mostrar_Resultado(jugador, crupier, ganancia):
    print()
    print(LINEA_SIMPLE)
    Mostrar_Mano("Crupier", crupier)
    Mostrar_Mano("Jugador", jugador)
    print(LINEA_SIMPLE)
    if Es_Blackjack(jugador) and ganancia > 0:
        print(f"¡BLACKJACK! Ganas {ganancia:.2f} €")
    elif Valor_Mano(jugador) > OBJETIVO:
        print(f"Te pasas de 21. Pierdes {-ganancia:.2f} €")
    elif ganancia > 0:
        print(f"¡Ganas {ganancia:.2f} €!")
    elif ganancia < 0:
        print(f"Pierdes {-ganancia:.2f} €")
    else:
        print("Empate. Recuperas tu apuesta.")
# Fin Mostrar_Resultado


# Función Jugar_Ronda
# Juega una ronda completa de blackjack
# Parámetro formal saldo Saldo antes de la ronda
# Retorna el saldo después de la ronda
def Jugar_Ronda(saldo):
    print()
    print(f"  Saldo: {saldo:.2f} €")
    apuesta = Pedir_Apuesta(saldo)
    baraja = Crea_Baraja()
    jugador = [baraja.pop(), baraja.pop()]
    crupier = [baraja.pop(), baraja.pop()]
    print()
    Mostrar_Mano("Crupier", crupier, True)
    Mostrar_Mano("Jugador", jugador)
    # Si alguien tiene blackjack natural no hay turnos
    if not (Es_Blackjack(jugador) or Es_Blackjack(crupier)):
        Turno_Jugador(baraja, jugador, crupier)
        if Valor_Mano(jugador) <= OBJETIVO:
            Turno_Crupier(baraja, crupier)
    ganancia = Calcula_Ganancia(jugador, crupier, apuesta)
    Mostrar_Resultado(jugador, crupier, ganancia)
    return saldo + ganancia
# Fin Jugar_Ronda


# Función Blackjack
# Juego principal de blackjack (varias rondas)
# Parámetro formal saldo Saldo al entrar a la mesa
# Retorna el saldo al salir de la mesa
def Blackjack(saldo):
    print()
    print(LINEA_DOBLE)
    print(f"{'BLACKJACK':^44}")
    print(LINEA_DOBLE)
    print("  Acércate a 21 sin pasarte. El blackjack paga 3 a 2.")
    print("  El crupier se planta con 17 o más.")
    seguir = "S"
    while saldo >= 1 and seguir == "S":
        saldo = Jugar_Ronda(saldo)
        if saldo >= 1:
            seguir = input("\n¿Otra ronda? (S/N) : ").upper()
    if saldo < 1:
        print("\nTe has quedado sin saldo para apostar.")
    return saldo
# Fin Blackjack


# ============================================================
# OTROS JUEGOS (pendientes)
# ============================================================

def Ruleta(saldo):
    print()
    print("Ruleta: próximamente...")
    return saldo


def Tragaperras(saldo):
    print()
    print("Tragaperras: próximamente...")
    return saldo


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================
# Inicio
Mostrar_Bienvenida()
nombre = Pedir_Nombre()
while opcion != 0:
    Mostrar_Lobby(nombre, saldo)
    opcion = Ingresa_Opcion()
    if opcion == 1:
        saldo = Blackjack(saldo)
    if opcion == 2:
        saldo = Ruleta(saldo)
    if opcion == 3:
        saldo = Tragaperras(saldo)
Mostrar_Despedida(nombre, saldo)
# Fin
