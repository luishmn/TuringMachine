<div align="center">

# Turing Machine — Binary Addition

**Máquina de Turing: Suma de Números Binarios · Turing Machine: Binary Number Addition**

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange?style=flat)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat)
![Type](https://img.shields.io/badge/Type-Automata%20Theory-blueviolet?style=flat)

</div>

---

## Español

### ¿Qué es este proyecto?

Este proyecto es una implementación visual e interactiva de una **máquina de Turing de 3 cintas** capaz de sumar dos números binarios de hasta 9 bits. Desarrollado como proyecto de la materia de Lenguajes y Autómatas I, combina la formalidad teórica de un modelo computacional clásico con una interfaz gráfica que permite observar el funcionamiento del cabezal, las transiciones de estado y la escritura del resultado en tiempo real.

---

### Capturas del proyecto

<div align="center">

![Interfaz principal](docs/screenshots/1_interfaz.png)

![Suma en proceso](docs/screenshots/2_proceso.gif)

| Antes | Después |
|:-:|:-:|
| ![Interfaz](docs/screenshots/1_interfaz.png) | ![Resultado](docs/screenshots/3_resultado.png) |

</div>

---

### Cómo funciona

La máquina opera sobre tres cintas dispuestas en filas:

- **Fila A** — primer número binario (operando 1)
- **Fila B** — segundo número binario (operando 2)
- **Fila C** — resultado de la suma

El cabezal recorre las cintas de **derecha a izquierda**, procesando un bit de cada operando por posición y escribiendo el bit resultado en la fila C. El símbolo `B` representa una celda en blanco (vacía).

---

### Tabla de transiciones

La lógica completa de la máquina está definida por las siguientes transiciones. Cada regla tiene la forma `estado lectura → nuevo_estado escritura dirección`:

| Estado actual | Lectura (A, B, C) | Nuevo estado | Escritura (A, B, C) | Dirección |
|:---:|:---:|:---:|:---:|:---:|
| q1 | 0, 0, B | q1 | 0, 0, 0 | ← |
| q1 | 0, 1, B | q1 | 0, 1, 1 | ← |
| q1 | 1, 0, B | q1 | 1, 0, 1 | ← |
| q1 | 1, 1, B | q2 | 1, 1, 0 | ← |
| q1 | B, B, B | q3 | B, B, B | → |
| q2 | 0, 0, B | q1 | 0, 0, 1 | ← |
| q2 | 0, 1, B | q2 | 0, 1, 0 | ← |
| q2 | 1, 0, B | q2 | 1, 0, 0 | ← |
| q2 | 1, 1, B | q2 | 1, 1, 1 | ← |
| q2 | B, B, B | q3 | B, B, 1 | → |

---

### Estados

| Estado | Significado |
|:---:|---|
| `q1` | Suma sin acarreo — el bit resultado es simplemente la suma de los dos bits actuales. |
| `q2` | Suma con acarreo — hay un acarreo pendiente de la posición anterior que se suma al bit actual. |
| `q3` | Estado final — la suma ha terminado y el resultado está escrito en la fila C. |

---

### Interfaz gráfica

La aplicación anima el proceso paso a paso:

- Las celdas que el cabezal está **leyendo** se resaltan en blanco.
- Las celdas que el cabezal **acaba de escribir** se muestran en rojo.
- Un indicador visual (flecha + etiqueta de estado) se desplaza horizontalmente siguiendo la posición del cabezal en cada paso.
- Al alcanzar el estado `q3`, la máquina se detiene y muestra el resultado completo en la fila C.

---

### Limitaciones

- Soporta números binarios de hasta **9 bits** por operando (valores de 0 a 511 en decimal).
- No maneja acarreo final que desborde los 9 bits disponibles en la cinta.

---

### Tecnologías utilizadas

| Librería | Uso |
|---|---|
| `tkinter` | Interfaz gráfica: cintas, cabezal y controles |
| `Pillow (PIL)` | Carga del ícono visual del cabezal |
| `time` | Pausas entre pasos para animar la ejecución |

---

### Instalación y ejecución

**Prerrequisitos:**
- Python 3.8 o superior.
- La imagen `img/flecha.png` en la misma carpeta que el script.

**Instalar dependencias:**
```bash
pip install pillow
```

**Ejecutar:**
```bash
python MT_SUMA.py
```

---

### Uso

1. Ingresar dos números binarios en los campos **Number 1** y **Number 2** (máximo 9 bits cada uno).
2. Presionar **Insert** para cargar los valores en las cintas.
3. Presionar **Start** para iniciar la ejecución paso a paso.
4. Al terminar, el resultado aparece en la fila C y se muestra un mensaje con el valor final.
5. Presionar **Reload** para limpiar las cintas e iniciar una nueva operación.

---

### Lo que aprendí construyendo este proyecto

Implementar una máquina de Turing desde cero me obligó a entender con precisión cómo un modelo de cómputo teórico, con solo un conjunto finito de estados y reglas de transición, es capaz de realizar una operación aritmética completa. Traducir esa lógica formal a código funcional, y además hacerla visible mediante una interfaz animada, fue un ejercicio que conectó la teoría de autómatas con la programación práctica de una forma que ningún ejercicio en papel logra replicar.

---

---

## English

### What is this project?

This project is a visual and interactive implementation of a **3-tape Turing machine** capable of adding two binary numbers of up to 9 bits. Developed as a project for a Languages and Automata I course, it combines the theoretical formalism of a classical computational model with a graphical interface that lets you observe the read/write head, state transitions, and result in real time.

---

### Screenshots

<div align="center">

![Main interface](docs/screenshots/1_interfaz.png)

![Addition in progress](docs/screenshots/2_proceso.gif)

| Before | After |
|:-:|:-:|
| ![Interface](docs/screenshots/1_interfaz.png) | ![Result](docs/screenshots/3_resultado.png) |

</div>

---

### How It Works

The machine operates over three tapes arranged in rows:

- **Row A** — first binary number (operand 1)
- **Row B** — second binary number (operand 2)
- **Row C** — result of the addition

The read/write head moves from **right to left**, processing one bit from each operand per position and writing the result bit onto row C. The symbol `B` represents a blank (empty) cell.

---

### Transition Table

The complete machine logic is defined by the following transitions. Each rule follows the form `current_state read → new_state write direction`:

| Current state | Read (A, B, C) | New state | Write (A, B, C) | Direction |
|:---:|:---:|:---:|:---:|:---:|
| q1 | 0, 0, B | q1 | 0, 0, 0 | ← |
| q1 | 0, 1, B | q1 | 0, 1, 1 | ← |
| q1 | 1, 0, B | q1 | 1, 0, 1 | ← |
| q1 | 1, 1, B | q2 | 1, 1, 0 | ← |
| q1 | B, B, B | q3 | B, B, B | → |
| q2 | 0, 0, B | q1 | 0, 0, 1 | ← |
| q2 | 0, 1, B | q2 | 0, 1, 0 | ← |
| q2 | 1, 0, B | q2 | 1, 0, 0 | ← |
| q2 | 1, 1, B | q2 | 1, 1, 1 | ← |
| q2 | B, B, B | q3 | B, B, 1 | → |

---

### States

| State | Meaning |
|:---:|---|
| `q1` | Addition without carry — the result bit is the straightforward sum of the two current bits. |
| `q2` | Addition with carry — there is a carry pending from the previous position that is added to the current bits. |
| `q3` | Final state — the addition is complete and the result is written on row C. |

---

### Graphical Interface

The application animates the process step by step:

- Cells the head is **reading** are highlighted in white.
- Cells the head has **just written** are shown in red.
- A visual indicator (arrow + state label) moves horizontally following the head's position at each step.
- Upon reaching state `q3`, the machine halts and displays the full result on row C.

---

### Limitations

- Supports binary numbers of up to **9 bits** per operand (values from 0 to 511 in decimal).
- Does not handle a final carry that would overflow the 9 bits available on the tape.

---

### Technologies Used

| Library | Purpose |
|---|---|
| `tkinter` | Graphical interface: tapes, head indicator, and controls |
| `Pillow (PIL)` | Loading the head's visual arrow icon |
| `time` | Delays between steps to animate execution |

---

### Setup & Execution

**Prerequisites:**
- Python 3.8 or higher.
- The image `img/flecha.png` in the same folder as the script.

**Install dependencies:**
```bash
pip install pillow
```

**Run:**
```bash
python MT_SUMA.py
```

---

### Usage

1. Enter two binary numbers in the **Number 1** and **Number 2** fields (up to 9 bits each).
2. Press **Insert** to load the values onto the tapes.
3. Press **Start** to begin the step-by-step execution.
4. When finished, the result appears on row C and a message displays the final value.
5. Press **Reload** to clear the tapes and start a new operation.

---

### What I Learned Building This Project

Implementing a Turing machine from scratch forced me to precisely understand how a theoretical model of computation — with only a finite set of states and transition rules — can carry out a complete arithmetic operation. Translating that formal logic into working code, and then making it visible through an animated interface, was an exercise that connected automata theory with practical programming in a way that no paper-based exercise can replicate.

---

<div align="center">

Jorge Rodriguez · [LinkedIn](https://www.linkedin.com/in/luis-sandoval-83b964257/)

</div>
