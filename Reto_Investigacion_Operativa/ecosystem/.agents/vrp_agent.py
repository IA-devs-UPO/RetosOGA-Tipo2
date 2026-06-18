import sys
import os
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp

# Asegurar que podemos importar optimization_tools
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from skills.optimization_tools import build_distance_matrix, print_vrp_solution

def create_data_model():
    """Genera datos sintéticos (dummy data) para el problema VRPTW con Pickup & Delivery."""
    data = {}
    # Coordenadas (x, y) de los nodos: [0] es el depósito. 
    # [1] y [2] son nodos de recolección (pickup).
    # [3] y [4] son nodos de entrega (delivery).
    locations = [
        (4, 4),  # 0: Depósito
        (2, 0),  # 1: Pickup A
        (8, 0),  # 2: Pickup B
        (2, 8),  # 3: Delivery A
        (8, 8),  # 4: Delivery B
    ]
    data['distance_matrix'] = build_distance_matrix(locations)
    
    # Pares de recogida y entrega: [pickup_index, delivery_index]
    data['pickups_deliveries'] = [
        [1, 3],  # Pickup A -> Delivery A
        [2, 4]   # Pickup B -> Delivery B
    ]
    
    # Demandas en cada nodo
    # Depósito: 0, Pickups: +10, Deliveries: -10
    data['demands'] = [0, 10, 10, -10, -10]
    
    # Ventanas de tiempo (min, max) para cada nodo
    data['time_windows'] = [
        (0, 100),  # 0: Depósito
        (0, 50),   # 1: Pickup A
        (0, 50),   # 2: Pickup B
        (20, 100), # 3: Delivery A
        (20, 100), # 4: Delivery B
    ]
    
    data['num_vehicles'] = 2
    data['vehicle_capacities'] = [15, 15]  # Capacidad máxima por vehículo
    data['depot'] = 0
    return data

def run():
    """
    Agente especializado en resolver el Problema de Enrutamiento de Vehículos con
    Ventanas de Tiempo y Entregas/Recogidas Simultáneas (VRPTW-PD).
    """
    print("\n--- [VRP Agent] Inicializando solucionador OR-Tools ---")
    data = create_data_model()
    
    # 1. Crear el Routing Index Manager
    manager = pywrapcp.RoutingIndexManager(
        len(data['distance_matrix']), data['num_vehicles'], data['depot']
    )
    
    # 2. Crear el modelo de enrutamiento
    routing = pywrapcp.RoutingModel(manager)
    
    # 3. Definir función de costo de distancia
    def distance_callback(from_index, to_index):
        # Convertir de índices de routing a índices del modelo de datos
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)
        return data['distance_matrix'][from_node][to_node]

    transit_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)
    
    # 4. Añadir Restricción de Capacidad
    def demand_callback(from_index):
        from_node = manager.IndexToNode(from_index)
        return data['demands'][from_node]

    demand_callback_index = routing.RegisterUnaryTransitCallback(demand_callback)
    routing.AddDimensionWithVehicleCapacity(
        demand_callback_index,
        0,  # null capacity slack
        data['vehicle_capacities'],  # vector de capacidades
        True,  # start cumul to zero
        'Capacity'
    )
    
    # 5. Añadir Restricción de Ventanas de Tiempo (Time Windows)
    # Reutilizamos la distancia como aproximación de tiempo (1 unidad de distancia = 1 unidad de tiempo)
    time_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.AddDimension(
        time_callback_index,
        100,  # tiempo máximo de espera en un nodo
        100,  # tiempo máximo por vehículo
        False,  # Don't force start cumul to zero (allows waiting)
        'Time'
    )
    time_dimension = routing.GetDimensionOrDie('Time')
    # Aplicar las ventanas de tiempo a cada nodo
    for node, time_window in enumerate(data['time_windows']):
        if node == data['depot']:
            continue
        index = manager.NodeToIndex(node)
        time_dimension.CumulVar(index).SetRange(time_window[0], time_window[1])
        
    # Ventana de tiempo del depósito para todos los vehículos
    for i in range(data['num_vehicles']):
        index = routing.Start(i)
        time_dimension.CumulVar(index).SetRange(data['time_windows'][data['depot']][0],
                                                data['time_windows'][data['depot']][1])
        
    # Instanciar el limitador de tiempo de la ruta global
    for i in range(data['num_vehicles']):
        routing.AddVariableMinimizedByFinalizer(
            time_dimension.CumulVar(routing.Start(i)))
        routing.AddVariableMinimizedByFinalizer(
            time_dimension.CumulVar(routing.End(i)))

    # 6. Añadir restricciones de Pickup and Delivery (Operaciones desacopladas)
    for request in data['pickups_deliveries']:
        pickup_index = manager.NodeToIndex(request[0])
        delivery_index = manager.NodeToIndex(request[1])
        # Asegurar que ambos nodos son visitados por el mismo vehículo
        routing.AddPickupAndDelivery(pickup_index, delivery_index)
        routing.solver().Add(
            routing.VehicleVar(pickup_index) == routing.VehicleVar(delivery_index))
        # Asegurar precedencia temporal: pickup ocurre antes que delivery
        routing.solver().Add(
            time_dimension.CumulVar(pickup_index) <= time_dimension.CumulVar(delivery_index))

    # 7. Configurar Parámetros de Búsqueda (Metaheurísticas ALNS)
    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PARALLEL_CHEAPEST_INSERTION)
    search_parameters.local_search_metaheuristic = (
        routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH) # Simulated Annealing / GLS acts similarly
    search_parameters.time_limit.FromSeconds(2) # Tiempo límite de cómputo razonable para testing

    # 8. Resolver
    print("Iniciando optimización. Evaluando metaheurísticas...")
    solution = routing.SolveWithParameters(search_parameters)

    # 9. Formatear y exportar la salida
    if solution:
        print("\n¡Solución óptima/factible encontrada!")
        print_vrp_solution(data, manager, routing, solution)
    else:
        print("\nNo se pudo encontrar una solución con las restricciones actuales.")

if __name__ == '__main__':
    run()
