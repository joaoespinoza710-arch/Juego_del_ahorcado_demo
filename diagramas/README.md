# Diagrama de flujo en RAPTOR (Paso 1)

`Ahorcado_Paso1.rap` es el diagrama de flujo de [`main.py`](../main.py). Se puede ejecutar en RAPTOR y juega la misma partida que el programa en Python: cada subdiagrama corresponde a una parte del código.

## Cómo ejecutarlo

1. Abre RAPTOR (Windows) y elige **File > Open** → `Ahorcado_Paso1.rap`.
2. Para verlo de corrido usa **Run > Execute to Completion**; para ir símbolo por símbolo, **Run > Step** (F10).
3. Escribe una letra en cada ventana de entrada. Los mensajes salen en la *MasterConsole* y las variables se ven en el panel de la izquierda.

## Subdiagramas

| Pestaña | Qué hace | En `main.py` |
|---|---|---|
| `main` | Elige la palabra, la oculta con `_` y repite los turnos hasta ganar o llegar a 6 errores. | `jugar()` |
| `Cargar_Palabras` | Guarda las 8 palabras en el arreglo `palabras`. | `PALABRAS = [...]` |
| `Mostrar_Palabra` | Separa las letras con espacios: `G _ T _`. | `mostrar_palabra()` |
| `Validar_Letra` | Pasa la letra a mayúscula y revisa que sea una sola letra de la A a la Z que no se haya usado. | `.upper()` y `validar_letra()` |
| `Buscar_Letra` | Recorre un texto para saber si contiene la letra. | el operador `in` |
| `Descubrir_Letra` | Pone la letra en todas las posiciones donde aparece. | `descubrir_letra()` |

Las imágenes de cada subdiagrama están en [`img/`](img/).

![Subdiagrama main](img/00_main.png)

## Diferencias entre RAPTOR y Python

- RAPTOR cuenta las posiciones desde 1 (`palabra[1]` es la primera letra); Python, desde 0.
- El ciclo de RAPTOR pregunta cuándo **salir** (`errores >= max_errores or descubierta = palabra`); el `while` de Python pregunta cuándo **seguir** (`errores < MAX_ERRORES and descubierta != palabra`). Es la misma condición, negada.
- RAPTOR no tiene `in` ni `upper()`: el primero se hace con `Buscar_Letra` y el segundo restando 32 al código ASCII de la letra.
- En el modo *Novice* los subdiagramas no reciben parámetros: usan las mismas variables que `main`. Por eso, antes de llamar a `Buscar_Letra`, se guarda en `buscar_en` el texto donde se va a buscar.
- Si el jugador escribe un número, RAPTOR lo guarda como número y no como texto; `Is_Number` lo detecta para tratarlo como entrada no válida.
- Los mensajes de RAPTOR van sin tildes para evitar problemas de codificación.
