import collections
from ortools.sat.python import cp_model

def create_data_model():
    """Genera datos sintéticos (dummy data) para Job Shop Scheduling."""
    # Data format: cada job es una lista de operaciones.
    # Cada operación es una tupla: (machine_id, processing_time, min_delay_after)
    # min_delay_after simula el "tiempo de curado/enfriamiento" necesario 
    # antes de que la siguiente operación del mismo job pueda comenzar.
    jobs_data = [
        # Job 0: Tarea 0 (Máquina 0, 3h, curado 2h) -> Tarea 1 (Máquina 1, 2h) -> Tarea 2 (Máquina 2, 2h)
        [(0, 3, 2), (1, 2, 0), (2, 2, 0)],
        # Job 1
        [(0, 2, 1), (2, 1, 0), (1, 4, 0)],
        # Job 2
        [(1, 4, 3), (2, 3, 0)]
    ]
    
    num_machines = 3
    
    return jobs_data, num_machines

def run():
    """
    Agente especializado en resolver el Problema de Programación de Tareas
    en Talleres (Job Shop Scheduling) con retardos temporales, utilizando
    el solucionador booleano/entero CP-SAT de Google OR-Tools.
    """
    print("\n--- [Scheduling Agent] Inicializando modelo CP-SAT ---")
    jobs_data, num_machines = create_data_model()
    
    model = cp_model.CpModel()
    
    # Calcular el horizonte máximo posible (la suma de todos los tiempos + todos los delays)
    horizon = sum(task[1] + task[2] for job in jobs_data for task in job)

    # Variables globales para guardar las referencias a las operaciones creadas
    # named tuple para organizar la info de la tarea
    task_type = collections.namedtuple('task_type', 'start end interval')
    all_tasks = {}
    machine_to_intervals = collections.defaultdict(list)

    # 1. Crear variables intervalares
    for job_id, job in enumerate(jobs_data):
        for task_id, task in enumerate(job):
            machine = task[0]
            duration = task[1]
            delay = task[2]
            suffix = f'_j{job_id}_t{task_id}'
            
            start_var = model.NewIntVar(0, horizon, 'start' + suffix)
            end_var = model.NewIntVar(0, horizon, 'end' + suffix)
            interval_var = model.NewIntervalVar(start_var, duration, end_var, 'interval' + suffix)
            
            all_tasks[job_id, task_id] = task_type(start=start_var, end=end_var, interval=interval_var)
            machine_to_intervals[machine].append(interval_var)

    # 2. Restricciones de precedencia dentro de un mismo job (incluyendo el min_delay de curado)
    for job_id, job in enumerate(jobs_data):
        for task_id in range(len(job) - 1):
            # La tarea actual
            current_task = all_tasks[job_id, task_id]
            # La tarea siguiente
            next_task = all_tasks[job_id, task_id + 1]
            
            # Recuperar el delay impuesto por la tarea actual
            delay = job[task_id][2]
            
            # Añadir la restricción: InicioSiguiente >= FinActual + Retardo
            model.Add(next_task.start >= current_task.end + delay)

    # 3. Restricciones de capacidad de las máquinas (No solapamiento / Disyuntiva)
    for machine in range(num_machines):
        model.AddNoOverlap(machine_to_intervals[machine])

    # 4. Función Objetivo: Minimizar el tiempo de finalización global (Makespan)
    obj_var = model.NewIntVar(0, horizon, 'makespan')
    # El Makespan debe ser mayor o igual al fin de la última tarea de CADA job
    model.AddMaxEquality(obj_var, [all_tasks[job_id, len(job) - 1].end for job_id, job in enumerate(jobs_data)])
    model.Minimize(obj_var)

    # 5. Resolver el modelo
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 10.0 # Time limit
    
    print("Iniciando motor de inferencia CDCL boolean/entero...")
    status = solver.Solve(model)

    # 6. Formatear salida
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print("\n¡Solución encontrada!")
        print(f"Makespan (Tiempo total de producción): {solver.ObjectiveValue()} unidades de tiempo")
        
        # Imprimir el itinerario estructurado
        print("\nPrograma Detallado por Máquina:")
        machine_schedules = collections.defaultdict(list)
        
        for job_id, job in enumerate(jobs_data):
            for task_id, task in enumerate(job):
                machine = task[0]
                task_data = all_tasks[job_id, task_id]
                start_val = solver.Value(task_data.start)
                end_val = solver.Value(task_data.end)
                machine_schedules[machine].append({
                    'job': job_id,
                    'task': task_id,
                    'start': start_val,
                    'end': end_val
                })
                
        # Ordenar e imprimir por máquina
        for machine in range(num_machines):
            print(f"\n[ Máquina {machine} ]")
            schedule = machine_schedules[machine]
            schedule.sort(key=lambda x: x['start'])
            for op in schedule:
                print(f"  Job {op['job']} (Operación {op['task']}): "
                      f"Inicio: {op['start']} -> Fin: {op['end']}")
    else:
        print("\nNo se encontró solución viable bajo las restricciones impuestas.")

if __name__ == '__main__':
    run()
