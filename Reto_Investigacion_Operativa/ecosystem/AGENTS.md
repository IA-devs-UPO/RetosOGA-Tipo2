# AGENTS.md

## Setup commands
- Instalar dependencias: `pip install -r requirements.txt`
- Configurar variables de entorno: `export GEMINI_API_KEY="your-api-key"`
- Ejecutar orquestador: `python orchestrator.py`

## Architecture & Agent Definitions
Este repositorio contiene un ecosistema de agentes basado en el Google Antigravity SDK diseñado para resolver retos de Investigación Operativa (Problemas Combinatorios NP-Duros Restringidos).

- **Orquestador Principal**: `orchestrator.py` (Enrutador de solicitudes).
- **Subagentes**: Ubicados en el directorio oculto `.agents/`.
  - `vrp_agent.py`: Experto en problemas de enrutamiento de vehículos con restricciones (VRP).
  - `scheduling_agent.py`: Experto en Job Shop Scheduling y asignación de recursos NP-Duros.
- **Skills/Tools**: Ubicados en `skills/`, proveen integraciones con librerías de optimización (ej. OR-Tools, PuLP).

## Code style
- Usar imports relativos añadiendo al `sys.path` cuando sea necesario para acceder a `.agents/`.
- Tipado estricto.
