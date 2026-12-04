# Juego del Ahorcado

Juego del Ahorcado para la consola, escrito en **Python 3** y con su diagrama de flujo en **RAPTOR**. Es el proyecto de la asignatura *Lógica de la programación* y parte del diseño de la Unidad 1 ([docs/diseno_unidad1.pdf](docs/diseno_unidad1.pdf)).

| | |
|---|---|
| **Institución** | Universidad Internacional del Ecuador |
| **Asignatura** | Lógica de la programación |
| **Estudiante** | Ayrton Joao Chiliquinga Maceira |
| **Docente** | Lilian Marlene Aman Ramos |
| **Estado** | Paso 1: primera versión jugable |

## Cómo jugar

```bash
python main.py        # en Windows también: py main.py
```

1. El programa elige una palabra secreta al azar y la muestra con un `_` por cada letra.
2. Escribe una letra (en mayúscula o minúscula) y presiona Enter.
3. Si la letra está en la palabra, aparece en todas sus posiciones; si no está, sumas un error.
4. Ganas si descubres la palabra antes de cometer 6 errores.

Una entrada vacía, un número, un símbolo, una letra con tilde o una letra repetida no cuentan como error: el programa avisa y vuelve a pedir la letra.

```text
=== JUEGO DEL AHORCADO ===
Adivina la palabra secreta. Tiene 4 letras y puedes fallar 6 veces.

Palabra: _ _ _ _
Letras usadas:
Intentos restantes: 6
Escribe una letra: a
¡Bien! La letra A está en la palabra.

Palabra: _ A _ _
Letras usadas: A
Intentos restantes: 6
Escribe una letra: z
La letra Z no está. Errores: 1 de 6
```

## Contenido del repositorio

```text
juego-del-ahorcado/
├── main.py                  # el juego
├── diagramas/
│   ├── Ahorcado_Paso1.rap   # diagrama de flujo en RAPTOR
│   ├── README.md            # qué hace cada subdiagrama
│   └── img/                 # imagen de cada subdiagrama
└── docs/
    ├── diseno_unidad1.pdf          # diseño de la Unidad 1
    └── bitacora_de_desarrollo.md   # decisiones y fuentes del Paso 1
```

## Preparación del entorno

| Herramienta | Para qué se usa |
|---|---|
| Python 3 | Ejecutar el juego. Solo usa `random`, que viene con Python. Probado con Python 3.11, 3.12 y 3.13. |
| Visual Studio Code + extensión *Python* | Editar y ejecutar el código. |
| Git y una cuenta de GitHub | Control de versiones y entrega del proyecto. |
| RAPTOR (Windows) | Abrir y ejecutar `diagramas/Ahorcado_Paso1.rap`. |

## Cómo está hecho

`main.py` tiene la lista de palabras, tres funciones cortas y la función `jugar()`, que contiene el ciclo del juego. Cada parte tiene su subdiagrama en RAPTOR:

| Código | Qué hace | Subdiagrama |
|---|---|---|
| `PALABRAS` | Lista de 8 palabras en mayúsculas y sin tildes. | `Cargar_Palabras` |
| `jugar()` | Elige la palabra y repite los turnos con un `while` hasta ganar o perder. | `main` |
| `mostrar_palabra()` | Separa las letras con espacios: `G _ T _`. | `Mostrar_Palabra` |
| `validar_letra()` | Revisa que sea una sola letra de la A a la Z y que no se haya usado. | `Validar_Letra` y `Buscar_Letra` |
| `descubrir_letra()` | Pone la letra en todas las posiciones donde aparece. | `Descubrir_Letra` |

Estructuras de control que usa:

- `while`: el ciclo de la partida, que sigue mientras queden intentos y falten letras.
- `for`: recorrer la palabra para mostrarla o para descubrir una letra.
- `if / else`: validar la entrada, decidir si hubo acierto o error, y decidir si se ganó o se perdió.

Las imágenes de los subdiagramas y las diferencias entre RAPTOR y Python están en [`diagramas/README.md`](diagramas/README.md).

![Subdiagrama main](diagramas/img/00_main.png)

## Avance por pasos

- [x] **Paso 1.** Repositorio y entorno; primera versión jugable con una lista fija de palabras; diagrama de flujo en RAPTOR que sigue el código.
- [ ] **Paso 2.** Categorías y dificultad, banco de palabras en un archivo, tildes y Ñ, arriesgar la palabra completa, dibujo del ahorcado, instrucciones, jugar de nuevo y salir; código organizado en capas y con pruebas.

Las decisiones de este paso y las fuentes consultadas están en [`docs/bitacora_de_desarrollo.md`](docs/bitacora_de_desarrollo.md).
