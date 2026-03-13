# 🔁 Algoritmos Recursivos con Programación Concurrente

## 📌 Descripción del Problema

Este proyecto implementa **cuatro algoritmos recursivos clásicos** combinados con **programación concurrente** para demostrar cómo la paralelización puede mejorar el rendimiento de problemas computacionalmente intensivos.

### Problemas Abordados

| Algoritmo | Técnica de Recursión | Técnica de Concurrencia |
|-----------|---------------------|------------------------|
| Fibonacci | Memoización + Recursión | `threading.Thread` |
| Merge Sort | Divide y vencerás | `multiprocessing.Pool` |
| Torres de Hanói | Reducción recursiva | — (demostración pura) |
| Búsqueda Binaria | Eliminación de mitades | `threading.Thread` |

---

## 🧠 Conceptos Clave

### Recursión
Una función es recursiva cuando **se llama a sí misma** para resolver subproblemas más pequeños. Requiere:
- **Caso base**: condición de parada que no genera más llamadas.
- **Caso recursivo**: llamada a la misma función con un problema más pequeño.

### Programación Concurrente
La concurrencia permite ejecutar múltiples tareas **"al mismo tiempo"** (o de manera intercalada), aprovechando mejor el hardware disponible mediante:
- **Threads** (`threading`): hilos que comparten memoria dentro del mismo proceso.
- **Procesos** (`multiprocessing`): procesos independientes que usan núcleos distintos de la CPU.

---

## 🚀 Cómo Ejecutar el Programa

### Requisitos
- Python 3.8 o superior
- No requiere instalación de librerías externas (solo módulos estándar de Python)

### Ejecución
```bash
python main.py
```

### Salida Esperada
El programa mostrará:
1. Tiempos de ejecución secuencial vs. concurrente de Fibonacci
2. Ordenamiento de 10,000 números con Merge Sort secuencial y paralelo
3. Los 15 movimientos del problema de Torres de Hanói con 4 discos
4. Resultados de búsqueda binaria simultánea sobre múltiples valores

---

## 📂 Estructura del Repositorio

```
proyecto_recursion_concurrencia/
│
├── main.py              # Código principal con todos los algoritmos
├── investigacion.docx   # Trabajo de investigación: Programación Concurrente
└── README.md            # Este archivo
```

---

## 🔍 Algoritmos en Detalle

### 1. Fibonacci Recursivo
- **Problema**: Calcular el n-ésimo número de Fibonacci.
- **Recursión**: `fib(n) = fib(n-1) + fib(n-2)`, con casos base `fib(0)=0`, `fib(1)=1`.
- **Concurrencia**: Múltiples valores se calculan en threads paralelos con un Lock para acceso seguro al diccionario de resultados.
- **Optimización**: Memoización transforma O(2ⁿ) → O(n).

### 2. Merge Sort Recursivo
- **Problema**: Ordenar una lista de 10,000 números aleatorios.
- **Recursión**: Divide la lista en mitades, ordena cada mitad recursivamente, luego las mezcla.
- **Concurrencia**: `multiprocessing.Pool` ordena fragmentos en procesos separados y los combina.
- **Complejidad**: O(n log n).

### 3. Torres de Hanói
- **Problema**: Mover N discos de la torre A a la torre C sin poner un disco mayor sobre uno menor.
- **Recursión**: Mover N-1 discos a auxiliar → mover disco mayor → mover N-1 discos a destino.
- **Movimientos mínimos**: 2ⁿ - 1.

### 4. Búsqueda Binaria Recursiva
- **Problema**: Encontrar elementos en una lista ordenada.
- **Recursión**: Compara el elemento del medio; descarta la mitad irrelevante y repite.
- **Concurrencia**: Múltiples búsquedas simultáneas en threads independientes.
- **Complejidad**: O(log n).

---

## 🎥 Video Demostrativo

> **Enlace:** [YouTube - Demostración del Programa](https://www.youtube.com/watch?v=ENLACE_AQUI)
>
> El video muestra la ejecución completa del programa, explicando cada sección y los resultados obtenidos.

---

## 👨‍💻 Autor

- **Nombre:** [Tu Nombre]
- **Matrícula:** [Tu Matrícula]  
- **Asignatura:** Programación — Algoritmos Recursivos y Programación Concurrente
- **Fecha:** 2025
