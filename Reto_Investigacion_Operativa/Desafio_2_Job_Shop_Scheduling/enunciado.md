# Desafío 2: Job Shop Scheduling con Dependencias Temporales y Precedencias Cruzadas

## Descripción del Problema
El **Problema de Programación de Tareas en Talleres (Job Shop Scheduling)** es un clásico de la optimización combinatoria en la clase NP-hard. En un entorno industrial competitivo real, programar los tiempos de las máquinas es vital para minimizar costos de inactividad y acelerar la producción. 

En este desafío, no solo se trata de asignar de forma óptima un conjunto de operaciones (que conforman un "trabajo" o "job") a un conjunto de máquinas limitadas, sino que se introduce una complejidad física y operativa crítica:

1. **Dependencias Temporales y Precedencias Cruzadas (Tiempos de Curado/Enfriamiento):**
   Ciertas tareas no pueden iniciarse inmediatamente después de la finalización de la operación previa. Se debe esperar un tiempo de procesamiento o reposo específico (por ejemplo, el tiempo de curado de un material químico o el enfriamiento de un componente térmico). Estas restricciones de precedencia enlazan las secuencias de múltiples recursos de manera simultánea, inyectando "retardos mínimos" (`min_delay`) obligatorios en el flujo de producción de cada trabajo, provocando que las máquinas puedan quedar inactivas forzosamente si no se optimiza bien el paralelismo.
   
2. **Restricciones de Máquina y Exclusividad Disyuntiva:**
   Cada máquina solo puede procesar una operación a la vez (No Overlap). La asignación concurrente y el solapamiento temporal están estrictamente prohibidos, lo que requiere un motor de resolución deductiva potente (como CP-SAT basado en lógica Booleana/Entera).

## Objetivos de Optimización
- **Minimizar el Makespan:** Encontrar el programa de producción que minimice el tiempo de finalización global (el momento en que la última tarea del último trabajo se completa).
- Respetar de forma estricta los requerimientos disyuntivos (evitar colisiones en una misma máquina).
- Satisfacer todos los tiempos muertos forzados de curado o enfriamiento que separan temporalmente operaciones dependientes.

## Input y Output
- **Entrada:** Una estructura de datos que representa múltiples "Jobs". Cada "Job" contiene una secuencia ordenada de operaciones. Por cada operación se indica: la máquina requerida, la duración o tiempo de procesamiento, y el retardo mínimo ("curado") que debe ocurrir antes de que la siguiente operación de este mismo Job pueda comenzar.
- **Salida:** Un cronograma o Diagrama de Gantt (textual o visual) que demuestre de forma explícita, para cada máquina, la secuencia de ejecución (hora de inicio y hora de fin de cada operación), logrando el Makespan óptimo global e indicando los tiempos muertos estratégicos.
