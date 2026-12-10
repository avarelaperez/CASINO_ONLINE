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
ANCHO_CARTA = 70        # Tamaño de las cartas dibujadas, en píxeles
ALTO_CARTA = 100
COLOR_SIMBOLO = {"CEREZA": "#C0392B", "LIMON": "#D4AC0D", "NARANJA": "#E67E22",
                 "CAMPANA": "#B7950B", "7": "#1F3A93"}   # Color del texto de cada símbolo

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
# Parámetro formal fila Si se indica, el botón se coloca en esa fila (a la izquierda)
# Retorna el botón
def Crear_Boton(texto, funcion, fila=None):
    if fila is None:
        boton = tk.Button(ventana, text=texto, font=FUENTE_NORMAL, width=20,
                          bg=COLOR_BOTON, command=funcion)
        boton.pack(pady=4)
    else:
        boton = tk.Button(fila, text=texto, font=FUENTE_NORMAL, width=14,
                          bg=COLOR_BOTON, command=funcion)
        boton.pack(side="left", padx=6)
    return boton
# Fin Crear_Boton


# Función Crear_Fila
# Crea una fila vacía para colocar varios botones uno al lado del otro
# Retorna la fila
def Crear_Fila():
    fila = tk.Frame(ventana, bg=COLOR_FONDO)
    fila.pack(pady=6)
    return fila
# Fin Crear_Fila


# Función Crear_Lienzo
# Crea un lienzo (Canvas) donde se pueden dibujar rectángulos, círculos y texto
# Parámetro formal ancho Ancho en píxeles
# Parámetro formal alto Alto en píxeles
# Retorna el lienzo
def Crear_Lienzo(ancho, alto):
    lienzo = tk.Canvas(ventana, width=ancho, height=alto, bg=COLOR_FONDO,
                       highlightthickness=0)
    lienzo.pack(pady=4)
    return lienzo
# Fin Crear_Lienzo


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
    elementos["rodillos"] = Crear_Lienzo(480, 120)
    Dibujar_Rodillos("?", "?", "?")
    elementos["apuesta"] = Crear_Casilla("¿Cuánto apuestas?")
    elementos["jugar"] = Crear_Boton("Girar", Girar_Tragaperras)
    elementos["mensaje"] = Crear_Texto("")
    Crear_Boton("Volver al lobby", Pantalla_Lobby)
    Actualizar_Saldo(elementos["jugar"])
# Fin Pantalla_Tragaperras


# Procedimiento Dibujar_Rodillos
# Dibuja las tres ventanas de la máquina con su símbolo
# Parámetro formal r1, r2, r3 Símbolo de cada rodillo ("?" si aún no se ha girado)
def Dibujar_Rodillos(r1, r2, r3):
    lienzo = elementos["rodillos"]
    lienzo.delete("all")          # Borra el dibujo anterior
    x = 10
    for simbolo in [r1, r2, r3]:
        lienzo.create_rectangle(x, 10, x + 140, 110, fill="white", outline=COLOR_BOTON, width=4)
        color = COLOR_SIMBOLO.get(simbolo, "gray")
        lienzo.create_text(x + 70, 60, text=simbolo, font=("Arial", 16, "bold"), fill=color)
        x = x + 160
# Fin Dibujar_Rodillos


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
    Dibujar_Rodillos(r1, r2, r3)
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
    elementos["bola"] = Crear_Lienzo(120, 120)
    elementos["mensaje"] = Crear_Texto("")
    Crear_Boton("Volver al lobby", Pantalla_Lobby)
    Actualizar_Saldo(elementos["jugar"])
# Fin Pantalla_Ruleta


# Procedimiento Dibujar_Bola
# Dibuja un círculo del color del número en el que ha caído la bola
# Parámetro formal numero Número entre 0 y 36
def Dibujar_Bola(numero):
    colores = {"ROJO": "#C0392B", "NEGRO": "black", "VERDE": "#1E8449"}
    lienzo = elementos["bola"]
    lienzo.delete("all")
    lienzo.create_oval(10, 10, 110, 110, fill=colores[bc.Color_Numero(numero)],
                       outline=COLOR_BOTON, width=4)
    lienzo.create_text(60, 60, text=str(numero), font=("Arial", 32, "bold"), fill="white")
# Fin Dibujar_Bola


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
    Dibujar_Bola(numero)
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

# Procedimiento Dibujar_Carta
# Dibuja una carta en un lienzo: rectángulo blanco con el número y el palo
# Parámetro formal lienzo Lienzo donde se dibuja
# Parámetro formal x Posición horizontal de la carta
# Parámetro formal carta Texto de la carta (ejemplo "K♥")
# Parámetro formal oculta Si es True se dibuja boca abajo
def Dibujar_Carta(lienzo, x, carta, oculta):
    if oculta:
        lienzo.create_rectangle(x, 5, x + ANCHO_CARTA, 5 + ALTO_CARTA,
                                fill="#1F3A93", outline="white", width=2)
        lienzo.create_text(x + ANCHO_CARTA / 2, 5 + ALTO_CARTA / 2, text="?",
                           font=("Arial", 26, "bold"), fill="white")
    else:
        rango = carta[:-1]       # Igual que en Valor_Carta: todo menos el palo
        palo = carta[-1]
        if palo in ("♥", "♦"):
            color = "#C0392B"    # Corazones y diamantes en rojo
        else:
            color = "black"
        lienzo.create_rectangle(x, 5, x + ANCHO_CARTA, 5 + ALTO_CARTA,
                                fill="white", outline="gray", width=2)
        lienzo.create_text(x + 14, 20, text=rango, font=("Arial", 13, "bold"), fill=color)
        lienzo.create_text(x + ANCHO_CARTA / 2, 5 + ALTO_CARTA / 2, text=palo,
                           font=("Arial", 30), fill=color)
# Fin Dibujar_Carta


# Procedimiento Dibujar_Mano
# Dibuja todas las cartas de una mano, una al lado de otra
# Parámetro formal lienzo Lienzo donde se dibuja
# Parámetro formal mano Lista de cartas
# Parámetro formal ocultar Si es True la segunda carta va boca abajo
def Dibujar_Mano(lienzo, mano, ocultar):
    lienzo.delete("all")
    # Para centrar las cartas: (ancho del lienzo - ancho de todas las cartas) / 2
    ancho_cartas = len(mano) * (ANCHO_CARTA + 10) - 10
    x = (int(lienzo.cget("width")) - ancho_cartas) / 2
    for i in range(len(mano)):
        Dibujar_Carta(lienzo, x, mano[i], ocultar and i == 1)
        x = x + ANCHO_CARTA + 10
# Fin Dibujar_Mano


# Procedimiento Mostrar_Manos
# Dibuja las cartas del crupier y del jugador y escribe sus sumas
# Parámetro formal ocultar Si es True se oculta la segunda carta del crupier
def Mostrar_Manos(ocultar):
    if ocultar:
        elementos["titulo_crupier"].config(text="Crupier")
    else:
        elementos["titulo_crupier"].config(text=f"Crupier (suma {bc.Valor_Mano(crupier)})")
    elementos["titulo_jugador"].config(text=f"Jugador (suma {bc.Valor_Mano(jugador)})")
    Dibujar_Mano(elementos["crupier"], crupier, ocultar)
    Dibujar_Mano(elementos["jugador"], jugador, False)
# Fin Mostrar_Manos


# Procedimiento Pantalla_Blackjack
def Pantalla_Blackjack():
    Limpiar_Pantalla()
    Crear_Texto("BLACKJACK", FUENTE_TITULO)
    Crear_Texto("Acércate a 21 sin pasarte. El blackjack paga 3 a 2. El crupier se planta con 17.")
    elementos["saldo"] = Crear_Texto(f"Saldo: {saldo:.2f} €", FUENTE_GRANDE)
    elementos["titulo_crupier"] = Crear_Texto("Crupier")
    elementos["crupier"] = Crear_Lienzo(720, 110)
    elementos["titulo_jugador"] = Crear_Texto("Jugador")
    elementos["jugador"] = Crear_Lienzo(720, 110)
    elementos["apuesta"] = Crear_Casilla("¿Cuánto apuestas?")
    fila = Crear_Fila()
    elementos["jugar"] = Crear_Boton("Repartir", Repartir, fila)
    elementos["pedir"] = Crear_Boton("Pedir carta", Pedir_Carta, fila)
    elementos["plantarse"] = Crear_Boton("Plantarse", Plantarse, fila)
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
ventana.geometry("900x760")
ventana.configure(bg=COLOR_FONDO)
Pantalla_Inicio()
ventana.mainloop()     # Espera a que el usuario pulse botones
# Fin
