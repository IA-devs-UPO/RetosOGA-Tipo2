"""
Módulo de herramientas de optimización comunes utilizadas por los agentes.
Provee funciones utilitarias y wrappers sobre librerías de optimización.
"""
import math

def build_distance_matrix(locations):
    """
    Construye una matriz de distancias euclidianas enteras a partir de una lista de coordenadas (x, y).
    Google OR-Tools Routing Model requiere que las distancias y pesos sean enteros.
    """
    num_locations = len(locations)
    matrix = []
    for i in range(num_locations):
        row = []
        for j in range(num_locations):
            if i == j:
                row.append(0)
            else:
                # Distancia euclidiana redondeada a entero
                dist = math.hypot(locations[i][0] - locations[j][0], 
                                  locations[i][1] - locations[j][1])
                row.append(int(round(dist)))
        matrix.append(row)
    return matrix

def print_vrp_solution(data, manager, routing, solution):
    """
    Imprime la solución del problema de enrutamiento de vehículos.
    """
    print(f'Objetivo de costo total: {solution.ObjectiveValue()}')
    total_distance = 0
    total_load = 0
    for vehicle_id in range(data['num_vehicles']):
        index = routing.Start(vehicle_id)
        plan_output = f'Ruta para el vehículo {vehicle_id}:\n'
        route_distance = 0
        route_load = 0
        while not routing.IsEnd(index):
            node_index = manager.IndexToNode(index)
            # Manejamos las demandas de recogida (positivas) y entrega (negativas)
            route_load += data['demands'][node_index]
            
            # Formateo del tiempo
            time_var = routing.GetDimensionOrDie('Time').CumulVar(index)
            time_min = solution.Min(time_var)
            time_max = solution.Max(time_var)
            
            plan_output += f' {node_index} Carga({route_load}) Tiempo({time_min},{time_max}) -> '
            previous_index = index
            index = solution.Value(routing.NextVar(index))
            route_distance += routing.GetArcCostForVehicle(
                previous_index, index, vehicle_id)
        
        node_index = manager.IndexToNode(index)
        time_var = routing.GetDimensionOrDie('Time').CumulVar(index)
        time_min = solution.Min(time_var)
        time_max = solution.Max(time_var)
        
        plan_output += f' {node_index} Carga({route_load}) Tiempo({time_min},{time_max})\n'
        plan_output += f'Distancia de la ruta: {route_distance} unidades\n'
        plan_output += f'Carga final de la ruta: {route_load}\n'
        print(plan_output)
        total_distance += route_distance
        total_load += route_load
    print(f'Distancia total de todas las rutas: {total_distance} unidades')
