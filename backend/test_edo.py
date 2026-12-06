import json
from app.engines.differential_equations.solve_ode import solve_ode_expression
eq = 'y' + chr(39) + ' + y = x'
print(json.dumps(solve_ode_expression(eq), indent=2, ensure_ascii=False))
