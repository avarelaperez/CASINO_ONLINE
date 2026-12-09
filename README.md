# CASINO_ONLINE
# Casino Virtual – Equipo 4

Proyecto AE03 de **Ciencias de la Computación y Programación** (UIE).

Casino virtual en Python con tres juegos: **Blackjack**, **Ruleta** y **Tragaperras**. El jugador empieza con 1000 € y, desde un lobby central, elige juego, apuesta y vuelve con el saldo actualizado hasta que decide salir.

## Archivos

| Archivo | Contenido |
|---|---|
| `casino_virtual.py` | Programa principal. **Es el que hay que ejecutar.** |
| `biblioteca_casino.py` | Biblioteca propia con las constantes y todas las funciones y procedimientos de los juegos. |
| `codigo_inicial.py` | Versión de desarrollo en un solo archivo. Se mantiene para conservar el historial de commits con la evolución del proyecto. |

## Cómo jugar

1. Necesitas Python 3; no hay que instalar nada más.
2. Descarga `casino_virtual.py` y `biblioteca_casino.py` y guárdalos **en la misma carpeta**.
3. Ejecuta `casino_virtual.py`.

Si aparece `ModuleNotFoundError: No module named 'biblioteca_casino'`, los dos archivos no están en la misma carpeta o la biblioteca se ha guardado con otro nombre.

## Juegos

- **Blackjack:** acércate a 21 sin pasarte. El crupier se planta con 17 y el blackjack natural paga 3 a 2.
- **Ruleta europea (0-36):** apuesta a número (paga 35 a 1), a rojo/negro o a par/impar (pagan 1 a 1). Si sale el 0, pierden las apuestas de color y de par/impar.
- **Tragaperras:** tres símbolos iguales multiplican la apuesta (CEREZA ×5, LIMÓN ×8, NARANJA ×10, CAMPANA ×15, 7 ×20); con dos iguales recuperas la apuesta.

## Historial de desarrollo

La evolución del código se ve en el historial general de commits del repositorio. Los commits anteriores a la separación en biblioteca y programa principal corresponden a `codigo_inicial.py` (antes llamado `casino_virtual.py`).

## Equipo

- Álvaro Varela (responsable)
- Gonzalo Jaspe
- Gonzalo Iglesias
- Mateo Rocha
- Pablo García
