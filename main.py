"""
=============================================================================
PROYECTO: Algoritmos Recursivos con Programación Concurrente
=============================================================================
Descripción:
    Este programa implementa varios algoritmos recursivos clásicos y los 
    combina con programación concurrente usando threads y multiprocessing
    de Python para demostrar cómo la concurrencia puede acelerar tareas
    computacionalmente intensivas.

Algoritmos implementados:
    1. Fibonacci recursivo (con memoización)
    2. Merge Sort recursivo (con concurrencia en división)
    3. Torres de Hanói recursivo
    4. Búsqueda binaria recursiva

Autor: Estudiante
Fecha: 2025
=============================================================================
"""

import threading
import multiprocessing
import time
import random
from functools import lru_cache


# =============================================================================
# 1. FIBONACCI RECURSIVO CON MEMOIZACIÓN
# =============================================================================

# Cache para almacenar resultados ya calculados (memoización)
fibonacci_cache = {}

def fibonacci_recursivo(n):
    """
    Calcula el n-ésimo número de Fibonacci usando recursión con memoización.
    
    La memoización evita recalcular subproblemas ya resueltos, convirtiendo
    la complejidad de O(2^n) a O(n).
    
    Caso base: fib(0) = 0, fib(1) = 1
    Caso recursivo: fib(n) = fib(n-1) + fib(n-2)
    
    Args:
        n (int): Posición en la secuencia de Fibonacci (n >= 0)
    
    Returns:
        int: El n-ésimo número de Fibonacci
    """
    # Casos base: retornar directamente sin llamada recursiva
    if n <= 0:
        return 0
    if n == 1:
        return 1
    
    # Verificar si el resultado ya fue calculado (memoización)
    if n in fibonacci_cache:
        return fibonacci_cache[n]
    
    # Llamada recursiva: dividir el problema en subproblemas más pequeños
    resultado = fibonacci_recursivo(n - 1) + fibonacci_recursivo(n - 2)
    
    # Guardar resultado en cache para evitar recalcular
    fibonacci_cache[n] = resultado
    return resultado


def fibonacci_concurrente(numeros):
    """
    Calcula múltiples números de Fibonacci concurrentemente usando threads.
    Cada número es calculado en un hilo separado.
    
    Args:
        numeros (list): Lista de posiciones de Fibonacci a calcular
    
    Returns:
        dict: Diccionario {n: fibonacci(n)} con los resultados
    """
    resultados = {}
    # Lock para proteger el acceso al diccionario compartido
    lock = threading.Lock()
    
    def calcular_fib(n):
        """Función interna para calcular y almacenar el resultado."""
        valor = fibonacci_recursivo(n)
        # Sección crítica: actualizar el diccionario compartido de forma segura
        with lock:
            resultados[n] = valor
    
    # Crear un hilo por cada número a calcular
    hilos = []
    for n in numeros:
        hilo = threading.Thread(target=calcular_fib, args=(n,))
        hilos.append(hilo)
    
    # Iniciar todos los hilos simultáneamente
    for hilo in hilos:
        hilo.start()
    
    # Esperar a que todos los hilos terminen antes de continuar
    for hilo in hilos:
        hilo.join()
    
    return resultados


# =============================================================================
# 2. MERGE SORT RECURSIVO (ORDENAMIENTO POR MEZCLA)
# =============================================================================

def merge_sort(lista):
    """
    Ordena una lista usando el algoritmo Merge Sort recursivo.
    
    Divide la lista en mitades, ordena cada mitad recursivamente y
    luego las combina (merge) en orden.
    
    Complejidad temporal: O(n log n)
    
    Caso base: Lista de 0 o 1 elementos (ya está ordenada)
    Caso recursivo: Dividir en mitades, ordenar cada mitad, mezclar
    
    Args:
        lista (list): Lista de elementos comparables a ordenar
    
    Returns:
        list: Nueva lista ordenada de menor a mayor
    """
    # Caso base: una lista de 0 o 1 elemento ya está ordenada
    if len(lista) <= 1:
        return lista
    
    # Encontrar el punto medio para dividir la lista
    punto_medio = len(lista) // 2
    
    # Llamada recursiva: ordenar la mitad izquierda
    mitad_izquierda = merge_sort(lista[:punto_medio])
    
    # Llamada recursiva: ordenar la mitad derecha
    mitad_derecha = merge_sort(lista[punto_medio:])
    
    # Combinar las dos mitades ordenadas
    return mezclar(mitad_izquierda, mitad_derecha)


def mezclar(izquierda, derecha):
    """
    Combina dos listas ordenadas en una sola lista ordenada.
    
    Args:
        izquierda (list): Primera lista ordenada
        derecha (list): Segunda lista ordenada
    
    Returns:
        list: Lista resultante con todos los elementos en orden
    """
    resultado = []
    i = 0  # Índice para la lista izquierda
    j = 0  # Índice para la lista derecha
    
    # Comparar elemento por elemento y añadir el menor al resultado
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] <= derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
    
    # Agregar los elementos restantes de cualquiera de las listas
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    
    return resultado


def merge_sort_paralelo_worker(args):
    """
    Función trabajadora para ordenar un fragmento de lista (usada en multiprocessing).
    
    Args:
        args (tuple): Tupla (fragmento_lista, índice) para identificar el resultado
    
    Returns:
        tuple: (fragmento_ordenado, índice)
    """
    fragmento, indice = args
    return merge_sort(fragmento), indice


def merge_sort_concurrente(lista):
    """
    Implementación de Merge Sort que usa múltiples procesos para ordenar
    fragmentos de la lista en paralelo, aprovechando varios núcleos de CPU.
    
    Args:
        lista (list): Lista de números a ordenar
    
    Returns:
        list: Lista ordenada
    """
    # Determinar cantidad de procesos según los núcleos disponibles
    num_procesos = min(multiprocessing.cpu_count(), 4)
    
    # Dividir la lista en fragmentos para cada proceso
    tam_fragmento = len(lista) // num_procesos
    fragmentos = []
    for i in range(num_procesos):
        inicio = i * tam_fragmento
        # El último fragmento toma todos los elementos restantes
        fin = inicio + tam_fragmento if i < num_procesos - 1 else len(lista)
        fragmentos.append((lista[inicio:fin], i))
    
    # Usar Pool de procesos para ordenar fragmentos en paralelo
    with multiprocessing.Pool(processes=num_procesos) as pool:
        resultados = pool.map(merge_sort_paralelo_worker, fragmentos)
    
    # Ordenar los resultados por índice para mantener el orden correcto
    resultados.sort(key=lambda x: x[1])
    fragmentos_ordenados = [r[0] for r in resultados]
    
    # Combinar todos los fragmentos ordenados usando merge recursivo
    while len(fragmentos_ordenados) > 1:
        nuevos_fragmentos = []
        for i in range(0, len(fragmentos_ordenados), 2):
            if i + 1 < len(fragmentos_ordenados):
                # Combinar dos fragmentos consecutivos
                nuevos_fragmentos.append(mezclar(fragmentos_ordenados[i], 
                                                  fragmentos_ordenados[i + 1]))
            else:
                # Si hay número impar de fragmentos, el último pasa directamente
                nuevos_fragmentos.append(fragmentos_ordenados[i])
        fragmentos_ordenados = nuevos_fragmentos
    
    return fragmentos_ordenados[0]


# =============================================================================
# 3. TORRES DE HANÓI RECURSIVO
# =============================================================================

movimientos_hanoi = []  # Lista global para registrar los movimientos

def torres_de_hanoi(n, origen, destino, auxiliar):
    """
    Resuelve el problema de las Torres de Hanói recursivamente.
    
    El problema consiste en mover n discos de la torre origen a la torre
    destino, usando una torre auxiliar, sin colocar un disco mayor sobre uno menor.
    
    Caso base: n = 1 → mover directamente el disco al destino
    Caso recursivo: 
        1. Mover n-1 discos de origen a auxiliar
        2. Mover el disco más grande de origen a destino
        3. Mover n-1 discos de auxiliar a destino
    
    Número mínimo de movimientos: 2^n - 1
    
    Args:
        n (int): Número de discos a mover
        origen (str): Torre de origen
        destino (str): Torre de destino
        auxiliar (str): Torre auxiliar de apoyo
    """
    global movimientos_hanoi
    
    # Caso base: solo queda un disco, moverlo directamente
    if n == 1:
        movimiento = f"  Mover disco 1: {origen} → {destino}"
        movimientos_hanoi.append(movimiento)
        return
    
    # Paso 1: Mover los n-1 discos superiores de origen a auxiliar
    # (usando destino como apoyo)
    torres_de_hanoi(n - 1, origen, auxiliar, destino)
    
    # Paso 2: Mover el disco más grande (n) de origen a destino
    movimiento = f"  Mover disco {n}: {origen} → {destino}"
    movimientos_hanoi.append(movimiento)
    
    # Paso 3: Mover los n-1 discos de auxiliar a destino
    # (usando origen como apoyo)
    torres_de_hanoi(n - 1, auxiliar, destino, origen)


# =============================================================================
# 4. BÚSQUEDA BINARIA RECURSIVA
# =============================================================================

def busqueda_binaria(lista, objetivo, inicio, fin):
    """
    Busca un elemento en una lista ordenada usando búsqueda binaria recursiva.
    
    En cada llamada, divide el espacio de búsqueda a la mitad.
    Complejidad: O(log n) - mucho más eficiente que búsqueda lineal O(n).
    
    Caso base: inicio > fin (elemento no encontrado) o lista[medio] == objetivo
    Caso recursivo: Buscar en la mitad izquierda o derecha según comparación
    
    Args:
        lista (list): Lista ORDENADA donde buscar
        objetivo: Elemento a encontrar
        inicio (int): Índice inicial del rango de búsqueda
        fin (int): Índice final del rango de búsqueda
    
    Returns:
        int: Índice del elemento si se encuentra, -1 si no existe
    """
    # Caso base: el rango de búsqueda está vacío (elemento no encontrado)
    if inicio > fin:
        return -1
    
    # Calcular el punto medio del rango actual
    medio = (inicio + fin) // 2
    
    # Caso base: encontramos el elemento en el punto medio
    if lista[medio] == objetivo:
        return medio
    
    # Caso recursivo: si el objetivo es menor, buscar en la mitad izquierda
    elif lista[medio] > objetivo:
        return busqueda_binaria(lista, objetivo, inicio, medio - 1)
    
    # Caso recursivo: si el objetivo es mayor, buscar en la mitad derecha
    else:
        return busqueda_binaria(lista, objetivo, medio + 1, fin)


def busqueda_concurrente(lista_ordenada, objetivos):
    """
    Busca múltiples elementos concurrentemente usando threads.
    
    Args:
        lista_ordenada (list): Lista ordenada donde buscar
        objetivos (list): Lista de elementos a buscar simultáneamente
    
    Returns:
        dict: {objetivo: índice} donde índice es -1 si no se encontró
    """
    resultados = {}
    lock = threading.Lock()
    
    def buscar(objetivo):
        """Función que ejecuta la búsqueda binaria para un objetivo."""
        indice = busqueda_binaria(lista_ordenada, objetivo, 0, len(lista_ordenada) - 1)
        with lock:
            resultados[objetivo] = indice
    
    # Crear y lanzar un hilo por cada elemento a buscar
    hilos = [threading.Thread(target=buscar, args=(obj,)) for obj in objetivos]
    
    for hilo in hilos:
        hilo.start()
    for hilo in hilos:
        hilo.join()
    
    return resultados


# =============================================================================
# FUNCIÓN PRINCIPAL - DEMOSTRACIÓN DE TODOS LOS ALGORITMOS
# =============================================================================

def separador(titulo):
    """Imprime un separador visual con título para mejor legibilidad."""
    print("\n" + "=" * 65)
    print(f"  {titulo}")
    print("=" * 65)


def main():
    """
    Función principal que demuestra el funcionamiento de todos los
    algoritmos recursivos con y sin concurrencia.
    """
    print("\n" + "=" * 65)
    print("  ALGORITMOS RECURSIVOS CON PROGRAMACIÓN CONCURRENTE")
    print("  Demostración Completa")
    print("=" * 65)

    # ─────────────────────────────────────────────────────────────────
    # DEMO 1: FIBONACCI RECURSIVO CON THREADS
    # ─────────────────────────────────────────────────────────────────
    separador("1. FIBONACCI RECURSIVO CON CONCURRENCIA (Threads)")
    
    numeros_fib = [10, 20, 30, 35, 38, 40]
    print(f"\n  Calculando Fibonacci para: {numeros_fib}")
    
    # Versión secuencial
    inicio = time.time()
    fibonacci_cache.clear()
    for n in numeros_fib:
        fibonacci_recursivo(n)
    tiempo_secuencial = time.time() - inicio
    print(f"\n  [SECUENCIAL]  Tiempo: {tiempo_secuencial:.4f}s")
    
    # Versión concurrente con threads
    fibonacci_cache.clear()
    inicio = time.time()
    resultados_fib = fibonacci_concurrente(numeros_fib)
    tiempo_concurrente = time.time() - inicio
    print(f"  [CONCURRENTE] Tiempo: {tiempo_concurrente:.4f}s  ({len(numeros_fib)} threads)")
    
    print("\n  Resultados:")
    for n in sorted(resultados_fib.keys()):
        print(f"    Fibonacci({n:2d}) = {resultados_fib[n]:,}")

    # ─────────────────────────────────────────────────────────────────
    # DEMO 2: MERGE SORT CON MULTIPROCESAMIENTO
    # ─────────────────────────────────────────────────────────────────
    separador("2. MERGE SORT RECURSIVO CON MULTIPROCESAMIENTO")
    
    tamano = 10_000
    lista_desordenada = [random.randint(1, 100_000) for _ in range(tamano)]
    print(f"\n  Lista de {tamano:,} números aleatorios")
    print(f"  Primeros 10 (desordenados): {lista_desordenada[:10]}")
    
    # Versión secuencial
    lista_copia = lista_desordenada[:]
    inicio = time.time()
    lista_ordenada_seq = merge_sort(lista_copia)
    tiempo_seq = time.time() - inicio
    print(f"\n  [SECUENCIAL]       Tiempo: {tiempo_seq:.4f}s")
    
    # Versión con múltiples procesos
    lista_copia = lista_desordenada[:]
    inicio = time.time()
    lista_ordenada_par = merge_sort_concurrente(lista_copia)
    tiempo_par = time.time() - inicio
    num_proc = min(multiprocessing.cpu_count(), 4)
    print(f"  [MULTIPROCESO]     Tiempo: {tiempo_par:.4f}s  ({num_proc} procesos)")
    
    # Verificar que ambas versiones producen el mismo resultado
    es_correcto = lista_ordenada_seq == lista_ordenada_par
    print(f"\n  Primeros 10 (ordenados): {lista_ordenada_seq[:10]}")
    print(f"  Verificación: {'✓ Ambas versiones coinciden' if es_correcto else '✗ Error en ordenamiento'}")

    # ─────────────────────────────────────────────────────────────────
    # DEMO 3: TORRES DE HANÓI
    # ─────────────────────────────────────────────────────────────────
    separador("3. TORRES DE HANÓI RECURSIVO")
    
    num_discos = 4
    movimientos_hanoi.clear()
    torres_de_hanoi(num_discos, "A", "C", "B")
    total_movimientos = len(movimientos_hanoi)
    movimientos_esperados = 2**num_discos - 1
    
    print(f"\n  Discos: {num_discos}  |  Movimientos: {total_movimientos}  "
          f"|  Mínimo esperado (2^{num_discos}-1): {movimientos_esperados}")
    print(f"\n  Secuencia completa de movimientos:")
    for mov in movimientos_hanoi:
        print(mov)
    
    print(f"\n  ✓ Solución óptima: {total_movimientos == movimientos_esperados}")

    # ─────────────────────────────────────────────────────────────────
    # DEMO 4: BÚSQUEDA BINARIA CONCURRENTE
    # ─────────────────────────────────────────────────────────────────
    separador("4. BÚSQUEDA BINARIA RECURSIVA CON THREADS")
    
    # Crear lista ordenada de ejemplo
    lista_busqueda = sorted(random.sample(range(1, 1001), 200))
    # Seleccionar algunos elementos que existen y otros que no
    objetivos_existentes = random.sample(lista_busqueda, 5)
    objetivos_inexistentes = [999, 1000, 500, 750, 123]
    objetivos = objetivos_existentes + objetivos_inexistentes
    
    print(f"\n  Lista de {len(lista_busqueda)} números ordenados (muestra)")
    print(f"  Buscando {len(objetivos)} valores simultáneamente con threads:")
    
    inicio = time.time()
    resultados_busqueda = busqueda_concurrente(lista_busqueda, objetivos)
    tiempo_busqueda = time.time() - inicio
    
    print(f"\n  Tiempo de búsqueda concurrente: {tiempo_busqueda:.4f}s")
    print(f"\n  Resultados:")
    for objetivo, indice in sorted(resultados_busqueda.items()):
        if indice != -1:
            print(f"    Valor {objetivo:4d} → Encontrado en índice {indice}")
        else:
            print(f"    Valor {objetivo:4d} → No encontrado en la lista")

    # ─────────────────────────────────────────────────────────────────
    # RESUMEN FINAL
    # ─────────────────────────────────────────────────────────────────
    separador("RESUMEN DE CONCEPTOS DEMOSTRADOS")
    print("""
  RECURSIÓN:
    • Fibonacci   → Caso base + llamada recursiva + memoización
    • Merge Sort  → Divide y vencerás + merge de sublistas
    • Hanói       → Reducción del problema N→(N-1) + N→(N-1)
    • B. Binaria  → Eliminación de mitades en cada llamada

  CONCURRENCIA:
    • Threads     → Fibonacci y Búsqueda Binaria en paralelo
    • Procesos    → Merge Sort con multiprocessing.Pool
    • Sincronización → threading.Lock para secciones críticas
    • Pool        → Distribución de trabajo entre núcleos CPU
    """)


if __name__ == "__main__":
    main()
