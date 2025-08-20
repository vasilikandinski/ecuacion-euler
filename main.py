import math

# Definimos la función diferencial: dy/dt = y
def f(t, y):
    return y

# Solución exacta
def exact_solution(t):
    return math.exp(t)

# Método de Euler
def euler(h, t0, y0, t_final):
    t_values = [t0]
    y_values = [y0]

    t = t0
    y = y0
    while t < t_final:
        y = y + h * f(t, y)
        t = round(t + h, 10)  # evitamos errores de redondeo
        t_values.append(t)
        y_values.append(y)

    return t_values, y_values

# Parámetros
h = 0.2
t0 = 0
y0 = 1
t_final = 1

# Ejecutar Euler
t_values, y_values = euler(h, t0, y0, t_final)

# Imprimir resultados
print("Método de Euler (h=0.2):")
for t, y in zip(t_values, y_values):
    print(f"t={t:.1f}, y≈{y:.6f}, exacto={exact_solution(t):.6f}, error={abs(y - exact_solution(t)):.6f}")
