# Desafío 1: Enrutamiento de Vehículos (VRPTW) con Operaciones Desacopladas

## Descripción del Problema
La toma de decisiones táctico-operativas en la industria logística se traduce con frecuencia en la resolución de problemas de optimización combinatoria pertenecientes a la clase NP-hard. En este desafío, debes abordar el **Problema de Enrutamiento de Vehículos con Ventanas de Tiempo (VRPTW)**, enfrentando un entorno logístico de alta complejidad que combina explosiones combinatorias de variables de decisión discretas con múltiples restricciones operativas mutuamente excluyentes o altamente acotadas.

A diferencia de un VRP tradicional, este desafío introduce restricciones físicas que dificultan la búsqueda de soluciones viables:

1. **Dinámica de Capacidad de los Vehículos (Intercalación de Carga/Descarga):** 
   La capacidad de carga de la flota cambia continuamente a lo largo de las rutas de distribución. Los vehículos ejecutan de manera intercalada operaciones de recolección (pickup) y entrega (delivery). Esta trayectoria no monótona de la capacidad introduce una fuerte interdependencia espacial y temporal en la viabilidad de la carga, requiriendo un control estricto para evitar violaciones de sobrepeso en cualquier punto de la ruta.
   
2. **Operaciones Desacopladas de Carga y Descarga:**
   Los sistemas modernos de distribución modelados en este reto exigen que las tareas de recogida y entrega estén vinculadas espacialmente pero puedan ser ejecutadas como eventos independientes. La recogida debe preceder temporalmente a la entrega. Esto duplica las variables de secuenciación y amplía sustancialmente el espacio de búsqueda del problema.

## Objetivos de Optimización
- **Minimizar la distancia/costo total** de las rutas empleadas por la flota de vehículos.
- Garantizar el cumplimiento estricto de las **Ventanas de Tiempo (Time Windows)** de cada cliente (tanto en los nodos de pickup como en los de delivery).
- Asegurar que ningún vehículo exceda su capacidad máxima en ningún momento del trayecto.
- Encontrar soluciones de alta calidad en tiempos de cómputo razonables, recomendando el uso de enfoques como **Búsqueda Adaptativa de Vecindario a Gran Escala (ALNS)** para evitar mínimos locales.

## Input y Output
- **Entrada:** Se suministrará un conjunto de datos (JSON o CSV) detallando el depósito, la flota (con sus capacidades de peso), y los nodos a visitar. Cada nodo incluirá coordenadas geográficas o matriz de distancia, su ventana de tiempo permisible `[min, max]`, su demanda de carga (positiva para recolecciones, negativa para entregas) y, en su caso, la vinculación `pickup-delivery`.
- **Salida:** Un archivo estructurado o reporte donde se muestre, para cada vehículo, la secuencia de nodos visitada, la hora exacta de llegada/salida en cada nodo, la carga actual del vehículo tras cada operación, y la métrica de costo global (distancia o tiempo total).
