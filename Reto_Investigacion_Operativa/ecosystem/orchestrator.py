import sys
import os
import argparse

# Añadir el directorio '.agents' al sys.path para importarlos directamente
agents_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".agents")
sys.path.append(agents_dir)

def main():
    parser = argparse.ArgumentParser(description="Orquestador del Reto de Investigación Operativa")
    parser.add_argument('--task', type=str, choices=['vrp', 'scheduling'], required=True,
                        help="El problema NP-Duro a resolver: 'vrp' o 'scheduling'")
    
    args = parser.parse_args()

    print("=========================================================")
    print(" Iniciando Orquestador del Reto de Investigación Operativa")
    print("=========================================================")
    print(f"Enrutando la solicitud al subagente especializado: {args.task.upper()}\n")
    
    if args.task == 'vrp':
        import vrp_agent
        vrp_agent.run()
    elif args.task == 'scheduling':
        import scheduling_agent
        scheduling_agent.run()

if __name__ == "__main__":
    main()
