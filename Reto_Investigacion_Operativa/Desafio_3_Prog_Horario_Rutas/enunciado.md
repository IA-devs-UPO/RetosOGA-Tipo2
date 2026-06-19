
### **Título del Desafío:** Programación Horaria y Enrutamiento de Buses Eléctricos Urbanos con Tráfico Dinámico

#### **1. Contexto del Problema**

La agencia de transporte metropolitano de una gran urbe está realizando la transición de su flota de autobuses hacia un esquema 100% eléctrico. Se cuenta con una flota homogénea de autobuses eléctricos que deben cubrir una serie de viajes obligatorios entre dos terminales principales de la ciudad (Punto $A$ y Punto $B$) compartiendo una única ruta física de ida y vuelta. El reto combinatorio consiste en asignar los viajes a los autobuses y programar los tiempos de salida de manera óptima bajo condiciones dinámicas de tráfico urbano y limitaciones estrictas de autonomía y descanso.

#### **2. Definición del Problema Operativo**

Los participantes deberán formular un modelo matemático o metaheurística para resolver instancias de planificación diaria que abarcan desde flotas pequeñas ($10$ autobuses) hasta flotas masivas de gran escala ($500$ autobuses).

#### **3. Restricciones Físicas y de Negocio**

El sistema debe respetar rigurosamente el siguiente conjunto de condiciones lógicas y operacionales:

* **Trip de Ida y Vuelta Obligatorio:** Ningún autobús asignado a un servicio puede realizar menos de 2 viajes consecutivos. Es decir, si sale de $A$, debe completar de manera obligatoria la secuencia de ida y vuelta $A \to B$ y $B \to A$ antes de poder ser retirado o reasignado.


* **Saturación de Salidas (Desacoplamiento Temporal):** Para evitar colapsos en las dársenas de pasajeros de los terminales, no está permitido que dos autobuses inicien una ruta exactamente en el mismo minuto.


* **Intervalo de Operación:** Ningún autobús puede iniciar un trayecto antes de las 04:00 AM ni después de las 11:55 PM.


* **Tiempos de Viaje Dependientes de la Hora:** La duración del trayecto no es fija. Debido a las fluctuaciones de tráfico en la ciudad, la duración del viaje varía según el intervalo de salida. Un viaje iniciado en la madrugada (04:00 AM - 07:00 AM) dura exactamente 6 horas; en hora punta de la tarde (05:00 PM - 08:00 PM) dura 8 horas; y en el horario nocturno tardío dura 7 horas.


* **Layover de Carga y Descanso:** Tras completar un viaje completo de ida y vuelta ($A \to B \to A$), cada vehículo debe someterse a una parada técnica obligatoria (*layover*) de un mínimo de 2 horas en el terminal de origen para que el conductor descanse y el autobús realice una carga rápida de baterías.



#### **4. Función Objetivo y Evaluación**

Se asignará puntuación en función de la minimización de la siguiente función de coste:

$$\min \quad Z = w_1 \cdot T_{\text{idle}} + w_2 \cdot N_{\text{activos}} - w_3 \cdot P_{\text{transportados}}$$

Donde $T_{\text{idle}}$ es el tiempo total acumulado de inactividad de los autobuses fuera de sus paradas técnicas (buses parados sin justificación), $N_{\text{activos}}$ es el número total de vehículos físicos utilizados en el día, $P_{\text{transportados}}$ es la estimación de la ocupación satisfecha, y los coeficientes $w$ representan las ponderaciones de coste fijadas por la empresa. El reto premiará a los algoritmos (como solucionadores CP-SAT de OR-Tools o metaheurísticas ALNS) que resuelvan las instancias de mayor escala en un tiempo máximo de cómputo de 5 minutos.


