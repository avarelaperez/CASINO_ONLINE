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


