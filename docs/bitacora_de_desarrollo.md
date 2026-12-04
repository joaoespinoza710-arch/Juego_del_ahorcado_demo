# Bitácora de desarrollo: Juego del Ahorcado

Este documento registra las decisiones del Paso 1, la información en la que se apoyan, las alternativas que se descartaron y la evaluación del resultado. Complementa el diseño de la Unidad 1 ([diseno_unidad1.pdf](diseno_unidad1.pdf)).

---

## Paso 1. Inicio del desarrollo y configuración del entorno

### 1.1 Entorno elegido

| Elemento | Decisión | Motivo |
|---|---|---|
| Lenguaje | Python 3, solo con el módulo `random` | La sintaxis de `while`, `for` e `if` se parece al pseudocódigo y no hay que instalar nada. |
| Editor | Visual Studio Code con la extensión *Python* | Ejecuta el programa y muestra los cambios de Git en la misma ventana. |
| Control de versiones | Git + repositorio en GitHub, rama `main`, etiqueta `paso-1` | Cada entrega queda marcada y se puede comparar con la siguiente. |
| Diagrama de flujo | RAPTOR, modo *Novice* | El diagrama se puede **ejecutar**, así se comprueba la lógica igual que el código. |

### 1.2 Información consultada y cómo se usó

1. **Desarrollo incremental** (Sommerville, 2016). Sommerville describe el desarrollo incremental: primero se construye una versión con lo esencial y en cada incremento se agregan funciones, lo que permite probar y recibir comentarios desde el inicio. *Cómo se usó:* el Paso 1 es el primer incremento: una partida completa solo con letras, una lista fija de palabras y 6 errores permitidos. *Evaluación crítica:* el mismo autor advierte que, si no se reorganiza el código, la estructura se deteriora a medida que se agregan incrementos. Por eso el Paso 2 empieza separando el código en capas antes de sumar funciones.

2. **RAPTOR como herramienta de diseño** (Carlisle et al., 2005). Los autores sostienen que los diagramas de flujo ejecutables reducen la carga de sintaxis y que sus estudiantes resolvieron mejor los algoritmos con RAPTOR que con un lenguaje tradicional. *Cómo se usó:* el diagrama se hizo a la par del código: cada función de `main.py` tiene su subdiagrama y los dos se probaron con las mismas jugadas. *Evaluación crítica:* el estudio lo hicieron los creadores de la herramienta en una sola institución, así que no se toma como regla general. Además, en el modo *Novice* los subdiagramas no reciben parámetros y comparten todas las variables; en Python, en cambio, cada función recibe sus datos y devuelve un resultado.

3. **Guía de estilo PEP 8** (van Rossum et al., 2001). Recomienda nombres `snake_case` para las funciones y MAYÚSCULAS para las constantes. *Cómo se usó:* `validar_letra()`, `descubrir_letra()`, `PALABRAS`, `MAX_ERRORES`. *Evaluación crítica:* los ejemplos de la guía están en inglés, pero la misma guía pide priorizar la coherencia dentro del proyecto; por eso los nombres están en español, como en el diseño.

4. **Documentación del módulo `random`** (Python Software Foundation, s. f.). `random.choice()` devuelve un elemento al azar de una secuencia que no esté vacía. *Cómo se usó:* elegir la palabra secreta de la lista. *Evaluación crítica:* la documentación advierte que estos números no sirven para fines de seguridad; para elegir una palabra en un juego eso no es un problema.

5. **Buenas prácticas de Git** (Chacon y Straub, 2014). Se recomienda guardar cambios pequeños con mensajes claros y marcar las versiones con etiquetas. *Cómo se usó:* un commit por avance y la etiqueta `paso-1`. *Evaluación crítica:* el libro también describe flujos con varias ramas; en un proyecto de una sola persona eso agrega trabajo sin un beneficio claro.

### 1.3 Posición adoptada

Empezar con una versión **simple que funcione de principio a fin** y que tenga su diagrama ejecutable, y dejar para el Paso 2 la organización en capas y las funciones adicionales.

Esta posición tiene límites: todo el programa está en un archivo, la entrada y la salida están mezcladas con las reglas del juego y no hay pruebas automáticas. La alternativa era construir desde el Paso 1 la arquitectura completa del diseño (Modelo, Vista y Controlador con pruebas). Su ventaja es que no habría que reorganizar después; su desventaja es que exige mucho código antes de tener algo jugable y es más difícil de explicar en esta etapa. Se eligió la versión simple, y la reorganización queda planificada para el Paso 2.

### 1.4 Avance entregado en el Paso 1

- Repositorio en GitHub con README, `.gitignore` y el diseño de la Unidad 1.
- `main.py`: partida completa con una lista de 8 palabras, validación de la entrada (una sola letra de la A a la Z, sin repetir) y fin de partida (gana al descubrir la palabra, pierde con 6 errores).
- `diagramas/Ahorcado_Paso1.rap`: 6 subdiagramas ejecutables que siguen a `main.py`, con sus imágenes.
- El programa y el diagrama se probaron con las mismas jugadas (ganar, perder, entradas no válidas y letras repetidas) y muestran los mismos mensajes.

### 1.5 Conclusiones del Paso 1 e implicaciones

- Hacer el diagrama junto con el código obligó a decidir casos concretos: una entrada vacía, un número o una letra repetida no cuentan como error. *Implicación:* esas reglas se mantienen en el Paso 2.
- RAPTOR no tiene el operador `in` ni `upper()`, así que hubo que construirlos con un ciclo y con los códigos ASCII. *Implicación:* el diagrama muestra pasos que en Python quedan ocultos, lo que ayuda a explicar la lógica.
- La lista fija y la regla de solo A–Z dejan fuera las tildes, la Ñ y las categorías del diseño. *Implicación:* el Paso 2 agrega el banco de palabras, la normalización de tildes, la Ñ, el dibujo del ahorcado y separa el código en capas con pruebas.

---

## Referencias

Carlisle, M. C., Wilson, T. A., Humphries, J. W., & Hadfield, S. M. (2005). RAPTOR: A visual programming environment for teaching algorithmic problem solving. *ACM SIGCSE Bulletin, 37*(1), 176–180. https://doi.org/10.1145/1047124.1047411

Chacon, S., & Straub, B. (2014). *Pro Git* (2.ª ed.). Apress. https://git-scm.com/book/es/v2

Python Software Foundation. (s. f.). *random: Generate pseudo-random numbers*. https://docs.python.org/3/library/random.html

Sommerville, I. (2016). *Software engineering* (10.ª ed.). Pearson.

van Rossum, G., Warsaw, B., & Coghlan, N. (2001). *PEP 8: Style guide for Python code*. https://peps.python.org/pep-0008/
