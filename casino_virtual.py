# Norma 1
# Programa casino_virtual
# Casino virtual con tres juegos: Blackjack, Ruleta y Tragaperras
# Realizado por: Gonzalo Jaspe, Gonzalo Iglesias, Mateo Rocha, Pablo García y Álvaro Varela
# Código de uso académico
# Fecha: 2026/11/04

# Norma 2
# Bibliotecas
import biblioteca_casino as bc   # Biblioteca propia con los juegos y utilidades

# Definiciones
# Variables
nombre = ""
saldo = bc.SALDO_INICIAL
opcion = -1

# Norma 3
# Inicio
bc.Mostrar_Bienvenida()
nombre = bc.Pedir_Nombre()
while opcion != 0:
    bc.Mostrar_Lobby(nombre, saldo)
    opcion = bc.Ingresa_Opcion()
    if opcion == 1:
        saldo = bc.Blackjack(saldo)
    if opcion == 2:
        saldo = bc.Ruleta(saldo)
    if opcion == 3:
        saldo = bc.Tragaperras(saldo)
bc.Mostrar_Despedida(nombre, saldo)
# Fin
