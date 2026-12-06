import json
from app.engines.differential_equations.solve_ode import solve_ode_expression

resultado = solve_ode_expression("y' + y = x")
print(json.dumps(resultado, indent=2, ensure_ascii=False))