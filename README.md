# Casino Virtual – Equipo 4

Proyecto AE03 de **Ciencias de la Computación y Programación** (UIE).

Casino virtual en Python con tres juegos: **Blackjack**, **Ruleta** y **Tragaperras**. El jugador empieza con 1000 € y, desde un lobby central, elige juego, apuesta y vuelve con el saldo actualizado hasta que decide salir.

## Archivos

| Archivo | Contenido |
|---|---|
| `casino_virtual.py` | Programa principal en consola. |
| `interfaz_casino.py` | Versión con interfaz gráfica (ventanas y botones, con tkinter). Usa la misma biblioteca. |
| `biblioteca_casino.py` | Biblioteca propia con las constantes y todas las funciones y procedimientos de los juegos. |
| `codigo_inicial.py` | Versión de desarrollo en un solo archivo. Se mantiene para conservar el historial de commits con la evolución del proyecto. |

## Cómo jugar

1. Necesitas Python 3; no hay que instalar nada más.
2. Descarga los archivos `.py` y guárdalos **en la misma carpeta**.
3. Ejecuta `interfaz_casino.py` para jugar con ventanas, o `casino_virtual.py` para jugar en la consola.

Si aparece `ModuleNotFoundError: No module named 'biblioteca_casino'`, los archivos no están en la misma carpeta o la biblioteca se ha guardado con otro nombre.

## Juegos

- **Blackjack:** acércate a 21 sin pasarte. El crupier se planta con 17 y el blackjack natural paga 3 a 2.
- **Ruleta europea (0-36):** apuesta a número (paga 35 a 1), a rojo/negro o a par/impar (pagan 1 a 1). Si sale el 0, pierden las apuestas de color y de par/impar.
- **Tragaperras:** tres símbolos iguales multiplican la apuesta (CEREZA ×5, LIMÓN ×8, NARANJA ×10, CAMPANA ×15, 7 ×20); con dos iguales recuperas la apuesta.

## Interfaz gráfica

`interfaz_casino.py` es la versión del casino con ventanas, hecha con **tkinter** (viene incluido con Python).

- **Pantallas:** inicio (nombre), lobby (nombre, saldo y botones de los juegos), una pantalla por juego y despedida con el saldo final.
- **Blackjack:** las cartas se dibujan en pantalla, con la segunda carta del crupier boca abajo hasta el final de la ronda. Botones *Repartir*, *Pedir carta* y *Plantarse*.
- **Ruleta:** se elige NÚMERO, ROJO, NEGRO, PAR o IMPAR, y la bola aparece como un círculo del color del número ganador.
- **Tragaperras:** tres rodillos dibujados y botón *Girar*.
- Las cartas, los rodillos y la bola no son imágenes: se dibujan con un `Canvas` (lienzo) de tkinter.

**Cómo está hecha:** la interfaz no repite la lógica de los juegos. Para los cálculos llama a las funciones de `biblioteca_casino.py` (`Calcula_Ganancia`, `Girar_Rodillo`, `Color_Numero`, `Rango`...), que no se han modificado. Solo sustituye las funciones que pedían o mostraban datos por consola (`input` y `print`) por botones, casillas y dibujos.

**Uso de IA:** con el permiso del profesor, la interfaz gráfica se ha desarrollado con ayuda de inteligencia artificial, porque en la asignatura no se han visto interfaces. El proceso está documentado en el registro de uso de IA. La lógica de los juegos y la biblioteca son trabajo del equipo.

Si al ejecutarla aparece `No module named 'tkinter'`, la instalación de Python no incluye tkinter: en Windows, reinstala Python desde python.org marcando la opción «tcl/tk and IDLE».

## Historial de desarrollo

La evolución del código se ve en el historial general de commits del repositorio. Los commits anteriores a la separación en biblioteca y programa principal corresponden a `codigo_inicial.py` (antes llamado `casino_virtual.py`).

## Equipo

- Álvaro Varela (responsable)
- Gonzalo Jaspe
- Gonzalo Iglesias
- Mateo Rocha
- Pablo García
