import sys
import os

# Ajustar PYTHONPATH para poder importar el ecosistema y la carpeta oculta de agentes
ecosystem_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../ecosystem'))
sys.path.append(ecosystem_dir)
sys.path.append(os.path.join(ecosystem_dir, '.agents'))

def main():
    print("=============================================================")
    print(" Ejecutando Resolución para el Desafío 1: VRP Restringido")
    print("=============================================================")
    
    # Importar el agente desde el ecosistema
    import vrp_agent
    
    # Ejecutar el proceso de optimización
    vrp_agent.run()
    
    print("\nDesafío 1 (VRP) completado.")

if __name__ == "__main__":
    main()
