# Norma 1
# Programa interfaz_casino
# Interfaz gráfica (ventanas y botones) del Casino Virtual
# Usa la biblioteca biblioteca_casino sin modificarla: la interfaz solo
# pide los datos con botones y casillas, y los cálculos los hace la biblioteca
# Realizado por: Gonzalo Jaspe, Gonzalo Iglesias, Mateo Rocha, Pablo García y Álvaro Varela
# Desarrollado con ayuda de IA (ver registro de uso de IA)
# Código de uso académico
# Fecha: 2026/12/09

# Norma 2
# Bibliotecas
import random
import tkinter as tk              # Biblioteca de ventanas incluida en Python
import biblioteca_casino as bc    # Nuestra biblioteca con los juegos

# Definiciones
# Constantes de aspecto
COLOR_FONDO = "#0B5D3B"           # Verde de mesa de casino
COLOR_TEXTO = "white"
COLOR_BOTON = "#F2C14E"           # Dorado
FUENTE_TITULO = ("Arial", 22, "bold")
FUENTE_NORMAL = ("Arial", 13)
FUENTE_GRANDE = ("Arial", 18, "bold")

# Variables
nombre = ""
saldo = bc.SALDO_INICIAL
ventana = None          # Ventana principal (se crea en el programa principal)
elementos = {}          # Guarda las etiquetas y casillas de la pantalla actual
baraja = []             # Estado de la ronda de Blackjack
jugador = []
crupier = []
apuesta_bj = 0

# Definiciones de Funciones y Procedimientos

# ============================================================
# PIEZAS COMUNES DE LA INTERFAZ
# ============================================================

# Procedimiento Limpiar_Pantalla
# Borra todo lo que hay en la ventana para dibujar otra pantalla
def Limpiar_Pantalla():
    for hijo in ventana.winfo_children():
        hijo.destroy()
    elementos.clear()
# Fin Limpiar_Pantalla


# Función Crear_Texto
# Crea una etiqueta de texto y la coloca en la ventana
# Parámetro formal texto Texto que se muestra
# Parámetro formal fuente Tipo de letra
# Retorna la etiqueta (para poder cambiar su texto más tarde)
def Crear_Texto(texto, fuente=FUENTE_NORMAL):
    etiqueta = tk.Label(ventana, text=texto, font=fuente, bg=COLOR_FONDO, fg=COLOR_TEXTO)
    etiqueta.pack(pady=4)
    return etiqueta
# Fin Crear_Texto


# Función Crear_Boton
# Crea un botón que ejecuta una función al pulsarlo
# Parámetro formal texto Texto del botón
# Parámetro formal funcion Función que se ejecuta al pulsarlo
# Retorna el botón
def Crear_Boton(texto, funcion):
    boton = tk.Button(ventana, text=texto, font=FUENTE_NORMAL, width=20,
                      bg=COLOR_BOTON, command=funcion)
    boton.pack(pady=4)
    return boton
# Fin Crear_Boton


# Función Crear_Casilla
# Crea una casilla para escribir con un texto delante
# Parámetro formal texto Texto que explica qué hay que escribir
# Retorna la casilla
def Crear_Casilla(texto):
    Crear_Texto(texto)
    casilla = tk.Entry(ventana, font=FUENTE_NORMAL, width=12, justify="center")
    casilla.pack(pady=4)
    return casilla
# Fin Crear_Casilla


# Función Leer_Apuesta
# Lee la apuesta escrita en la casilla de la pantalla y la valida
# igual que Pedir_Apuesta: entero entre 1 y el saldo
# Retorna la apuesta, o 0 si no es válida
def Leer_Apuesta():
    texto = elementos["apuesta"].get()
    maximo = int(saldo)
    if texto.isdigit() and bc.Rango(int(texto), 1, maximo):
        return int(texto)
    elementos["mensaje"].config(text=f"Apuesta incorrecta: escribe un número entre 1 y {maximo}")
    return 0
# Fin Leer_Apuesta


# Procedimiento Actualizar_Saldo
# Muestra el saldo actual y desactiva el botón de jugar si no queda saldo
# Parámetro formal boton Botón de jugar de la pantalla
def Actualizar_Saldo(boton):
    elementos["saldo"].config(text=f"Saldo: {saldo:.2f} €")
    if saldo < 1:
        boton.config(state="disabled")
        elementos["mensaje"].config(text="Te has quedado sin saldo para apostar.")
# Fin Actualizar_Saldo


# ============================================================
# PANTALLAS DEL LOBBY
# ============================================================

# Procedimiento Pantalla_Inicio
# Bienvenida y petición del nombre
def Pantalla_Inicio():
    Limpiar_Pantalla()
    Crear_Texto(bc.NOMBRE_CASINO, FUENTE_TITULO)
    Crear_Texto(f"¡Bienvenido! Empiezas con {bc.SALDO_INICIAL:.2f} € de saldo.")
    elementos["nombre"] = Crear_Casilla("¿Cómo te llamas?")
    Crear_Boton("Entrar", Entrar)
    elementos["mensaje"] = Crear_Texto("")
# Fin Pantalla_Inicio


# Procedimiento Entrar
# Comprueba el nombre (igual que Pedir_Nombre) y pasa al lobby
def Entrar():
    global nombre
    texto = elementos["nombre"].get()
    if texto == "":
        elementos["mensaje"].config(text="El nombre no puede estar vacío")
    else:
        nombre = texto
        Pantalla_Lobby()
# Fin Entrar


# Procedimiento Pantalla_Lobby
# Muestra nombre, saldo y los juegos disponibles
def Pantalla_Lobby():
    Limpiar_Pantalla()
    Crear_Texto(bc.NOMBRE_CASINO, FUENTE_TITULO)
    Crear_Texto(f"Jugador: {nombre}")
    Crear_Texto(f"Saldo: {saldo:.2f} €", FUENTE_GRANDE)
    Crear_Texto("JUEGOS DISPONIBLES")
    botones = [Crear_Boton("Blackjack", Pantalla_Blackjack),
               Crear_Boton("Ruleta", Pantalla_Ruleta),
               Crear_Boton("Tragaperras", Pantalla_Tragaperras)]
    Crear_Boton("Salir del casino", Pantalla_Despedida)
    if saldo < 1:
        for boton in botones:
            boton.config(state="disabled")
        Crear_Texto("No te queda saldo para apostar.")
# Fin Pantalla_Lobby


# Procedimiento Pantalla_Despedida
# Despedida con el saldo final y botón para cerrar
def Pantalla_Despedida():
    Limpiar_Pantalla()
    Crear_Texto(bc.NOMBRE_CASINO, FUENTE_TITULO)
    Crear_Texto(f"¡Hasta pronto, {nombre}!", FUENTE_GRANDE)
    Crear_Texto(f"Te vas con {saldo:.2f} €")
    Crear_Boton("Cerrar", ventana.destroy)
# Fin Pantalla_Despedida


# ============================================================
# TRAGAPERRAS
# ============================================================

# Procedimiento Pantalla_Tragaperras
def Pantalla_Tragaperras():
    Limpiar_Pantalla()
    Crear_Texto("TRAGAPERRAS", FUENTE_TITULO)
    Crear_Texto("Tres iguales: CEREZA x5 | LIMON x8 | NARANJA x10 | CAMPANA x15 | 7 x20")
    Crear_Texto("Dos iguales: recuperas la apuesta.")
    elementos["saldo"] = Crear_Texto(f"Saldo: {saldo:.2f} €", FUENTE_GRANDE)
    elementos["rodillos"] = Crear_Texto("|   ?   |   ?   |   ?   |", FUENTE_GRANDE)
    elementos["apuesta"] = Crear_Casilla("¿Cuánto apuestas?")
    elementos["jugar"] = Crear_Boton("Girar", Girar_Tragaperras)
    elementos["mensaje"] = Crear_Texto("")
    Crear_Boton("Volver al lobby", Pantalla_Lobby)
    Actualizar_Saldo(elementos["jugar"])
# Fin Pantalla_Tragaperras


# Procedimiento Girar_Tragaperras
# Se ejecuta al pulsar Girar. Hace lo mismo que Jugar_Tirada_Tragaperras
def Girar_Tragaperras():
    global saldo
    apuesta = Leer_Apuesta()
    if apuesta == 0:
        return
    r1 = bc.Girar_Rodillo()
    r2 = bc.Girar_Rodillo()
    r3 = bc.Girar_Rodillo()
    elementos["rodillos"].config(text=f"| {r1} | {r2} | {r3} |")
    ganancia = bc.Calcula_Ganancia_Tragaperras(r1, r2, r3, apuesta)
    saldo = saldo + ganancia
    if ganancia > 0:
        elementos["mensaje"].config(text=f"¡PREMIO! Ganas {ganancia:.2f} €")
    elif ganancia == 0:
        elementos["mensaje"].config(text="Dos iguales. Recuperas tu apuesta.")
    else:
        elementos["mensaje"].config(text=f"Pierdes {-ganancia:.2f} €")
    Actualizar_Saldo(elementos["jugar"])
# Fin Girar_Tragaperras


# ============================================================
# RULETA
# ============================================================

# Procedimiento Pantalla_Ruleta
def Pantalla_Ruleta():
    Limpiar_Pantalla()
    Crear_Texto("RULETA", FUENTE_TITULO)
    Crear_Texto("Número: paga 35 a 1 | Color o par/impar: paga 1 a 1 (el 0 hace perder)")
    elementos["saldo"] = Crear_Texto(f"Saldo: {saldo:.2f} €", FUENTE_GRANDE)
    # Opción elegida: guarda un texto ("NUMERO", "ROJO", "NEGRO", "PAR" o "IMPAR")
    elementos["opcion"] = tk.StringVar(value="ROJO")
    fila = tk.Frame(ventana, bg=COLOR_FONDO)
    fila.pack(pady=4)
    for texto in ["NUMERO", "ROJO", "NEGRO", "PAR", "IMPAR"]:
        tk.Radiobutton(fila, text=texto, value=texto, variable=elementos["opcion"],
                       font=FUENTE_NORMAL, bg=COLOR_FONDO, fg=COLOR_TEXTO,
                       selectcolor=COLOR_FONDO).pack(side="left", padx=4)
    elementos["numero"] = Crear_Casilla("Número (solo si apuestas a NUMERO, de 0 a 36)")
    elementos["apuesta"] = Crear_Casilla("¿Cuánto apuestas?")
    elementos["jugar"] = Crear_Boton("Girar la ruleta", Girar_Ruleta)
    elementos["bola"] = Crear_Texto("", FUENTE_GRANDE)
    elementos["mensaje"] = Crear_Texto("")
    Crear_Boton("Volver al lobby", Pantalla_Lobby)
    Actualizar_Saldo(elementos["jugar"])
# Fin Pantalla_Ruleta


# Procedimiento Girar_Ruleta
# Se ejecuta al pulsar Girar. Hace lo mismo que Jugar_Tirada:
# traduce la opción al tipo y la elección que usa Calcula_Ganancia_Ruleta
def Girar_Ruleta():
    global saldo
    opcion = elementos["opcion"].get()
    if opcion == "NUMERO":
        texto = elementos["numero"].get()
        if not (texto.isdigit() and bc.Rango(int(texto), 0, 36)):
            elementos["mensaje"].config(text="Valor incorrecto: el número debe estar entre 0 y 36")
            return
        tipo = 1
        eleccion = int(texto)
    elif opcion == "ROJO":
        tipo, eleccion = 2, 1
    elif opcion == "NEGRO":
        tipo, eleccion = 2, 2
    elif opcion == "PAR":
        tipo, eleccion = 3, 1
    else:   # "IMPAR"
        tipo, eleccion = 3, 2
    apuesta = Leer_Apuesta()
    if apuesta == 0:
        return
    numero = random.randint(0, 36)
    elementos["bola"].config(text=f"La bola cae en el {numero} ({bc.Color_Numero(numero)})")
    ganancia = bc.Calcula_Ganancia_Ruleta(tipo, eleccion, numero, apuesta)
    saldo = saldo + ganancia
    if ganancia > 0:
        elementos["mensaje"].config(text=f"¡Ganas {ganancia:.2f} €!")
    else:
        elementos["mensaje"].config(text=f"Pierdes {-ganancia:.2f} €")
    Actualizar_Saldo(elementos["jugar"])
# Fin Girar_Ruleta


# ============================================================
# BLACKJACK
# ============================================================

# Función Texto_Mano
# Hace lo mismo que Mostrar_Mano, pero devuelve el texto en vez de imprimirlo
# Parámetro formal mano Lista de cartas
# Parámetro formal ocultar Si es True se oculta la segunda carta
# Retorna el texto de la mano
def Texto_Mano(mano, ocultar=False):
    if ocultar:
        return f"{mano[0]}  [?]"
    return f"{'  '.join(mano)}   (suma {bc.Valor_Mano(mano)})"
# Fin Texto_Mano


# Procedimiento Mostrar_Manos
# Escribe en la pantalla las cartas del crupier y del jugador
# Parámetro formal ocultar Si es True se oculta la segunda carta del crupier
def Mostrar_Manos(ocultar):
    elementos["crupier"].config(text="Crupier: " + Texto_Mano(crupier, ocultar))
    elementos["jugador"].config(text="Jugador: " + Texto_Mano(jugador))
# Fin Mostrar_Manos


# Procedimiento Pantalla_Blackjack
def Pantalla_Blackjack():
    Limpiar_Pantalla()
    Crear_Texto("BLACKJACK", FUENTE_TITULO)
    Crear_Texto("Acércate a 21 sin pasarte. El blackjack paga 3 a 2. El crupier se planta con 17.")
    elementos["saldo"] = Crear_Texto(f"Saldo: {saldo:.2f} €", FUENTE_GRANDE)
    elementos["crupier"] = Crear_Texto("Crupier: ", FUENTE_GRANDE)
    elementos["jugador"] = Crear_Texto("Jugador: ", FUENTE_GRANDE)
    elementos["apuesta"] = Crear_Casilla("¿Cuánto apuestas?")
    elementos["jugar"] = Crear_Boton("Repartir", Repartir)
    elementos["pedir"] = Crear_Boton("Pedir carta", Pedir_Carta)
    elementos["plantarse"] = Crear_Boton("Plantarse", Plantarse)
    elementos["mensaje"] = Crear_Texto("")
    elementos["volver"] = Crear_Boton("Volver al lobby", Pantalla_Lobby)
    elementos["pedir"].config(state="disabled")
    elementos["plantarse"].config(state="disabled")
    Actualizar_Saldo(elementos["jugar"])
# Fin Pantalla_Blackjack


# Procedimiento Repartir
# Se ejecuta al pulsar Repartir: empieza una ronda (como Jugar_Ronda)
def Repartir():
    global baraja, jugador, crupier, apuesta_bj
    apuesta_bj = Leer_Apuesta()
    if apuesta_bj == 0:
        return
    baraja = bc.Crea_Baraja()
    jugador = [baraja.pop(), baraja.pop()]
    crupier = [baraja.pop(), baraja.pop()]
    elementos["mensaje"].config(text="")
    Mostrar_Manos(True)
    # Si alguien tiene blackjack natural no hay turnos
    if bc.Es_Blackjack(jugador) or bc.Es_Blackjack(crupier):
        Terminar_Ronda()
    else:
        # Durante la ronda solo se puede pedir carta o plantarse
        elementos["jugar"].config(state="disabled")
        elementos["volver"].config(state="disabled")
        elementos["pedir"].config(state="normal")
        elementos["plantarse"].config(state="normal")
# Fin Repartir


# Procedimiento Pedir_Carta
# Se ejecuta al pulsar Pedir carta (sustituye a la opción P de Turno_Jugador)
def Pedir_Carta():
    jugador.append(baraja.pop())
    Mostrar_Manos(True)
    # Con 21 o más el turno del jugador termina solo
    if bc.Valor_Mano(jugador) >= bc.OBJETIVO:
        Plantarse()
# Fin Pedir_Carta


# Procedimiento Plantarse
# Se ejecuta al pulsar Plantarse (opción T): juega el crupier y acaba la ronda
def Plantarse():
    if bc.Valor_Mano(jugador) <= bc.OBJETIVO:
        bc.Turno_Crupier(baraja, crupier)
    Terminar_Ronda()
# Fin Plantarse


# Procedimiento Terminar_Ronda
# Calcula la ganancia, actualiza el saldo y muestra el resultado
# (como Mostrar_Resultado)
def Terminar_Ronda():
    global saldo
    ganancia = bc.Calcula_Ganancia(jugador, crupier, apuesta_bj)
    saldo = saldo + ganancia
    Mostrar_Manos(False)
    if bc.Es_Blackjack(jugador) and ganancia > 0:
        texto = f"¡BLACKJACK! Ganas {ganancia:.2f} €"
    elif bc.Valor_Mano(jugador) > bc.OBJETIVO:
        texto = f"Te pasas de 21. Pierdes {-ganancia:.2f} €"
    elif ganancia > 0:
        texto = f"¡Ganas {ganancia:.2f} €!"
    elif ganancia < 0:
        texto = f"Pierdes {-ganancia:.2f} €"
    else:
        texto = "Empate. Recuperas tu apuesta."
    elementos["mensaje"].config(text=texto)
    elementos["pedir"].config(state="disabled")
    elementos["plantarse"].config(state="disabled")
    elementos["jugar"].config(state="normal")
    elementos["volver"].config(state="normal")
    Actualizar_Saldo(elementos["jugar"])
# Fin Terminar_Ronda


# Norma 3
# Inicio
ventana = tk.Tk()
ventana.title(bc.NOMBRE_CASINO)
ventana.geometry("820x640")
ventana.configure(bg=COLOR_FONDO)
Pantalla_Inicio()
ventana.mainloop()     # Espera a que el usuario pulse botones
# Fin
