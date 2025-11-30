import wooldridge as wd
import statsmodels.api as sm
import pandas as pd
from tabulate import tabulate # <- IMPORTACIÓN AÑADIDA
from pathlib import Path
from datetime import datetime

# Dataset completo de salarios
df = wd.data('wage1')

# --- Visualización de la tabla con formato profesional ---
print("--- Visualización de una muestra de los datos ('wage1') ---")
# Seleccionamos las primeras 10 filas para mostrar
df_head = df.head(10)
# Creamos la tabla formateada
tabla_formateada = tabulate(df_head, headers='keys', tablefmt='psql', showindex=False)
print(tabla_formateada)
print("----------------------------------------------------------\\n")


# --- Inicio del análisis del modelo ---
print("Variables disponibles para el modelo:", df.columns.tolist())

# Modelo: wage = β₀ + β₁*educ + β₂*exper + ε
# --- Modelos ampliados ---
# 1) Modelo base: wage = β₀ + β₁*educ + β₂*exper + ε
X_base = df[['educ', 'exper']]  # Variables independientes (base)
Y_wage = df['wage']             # Variable dependiente - nivel

# 2) Modelo ampliado: añadimos tenure y female + controles básicos
vars_ampliadas = ['educ', 'exper', 'tenure', 'female', 'nonwhite', 'married', 'numdep', 'smsa']
X_full = df[vars_ampliadas]

# 3) Alternativa con log(wage) (interpretación porcentual) y dummies de ocupación/industria
Y_lwage = df['lwage']
categorical_controls = ['profocc', 'clerocc', 'servocc', 'construc', 'trade', 'services']
X_withcats = pd.concat([df[vars_ampliadas], df[categorical_controls]], axis=1)

# Añadir constantes
X_base = sm.add_constant(X_base)
X_full = sm.add_constant(X_full)
X_withcats = sm.add_constant(X_withcats)

# Ajuste de modelos OLS
modelo_base = sm.OLS(Y_wage, X_base).fit()
modelo_full = sm.OLS(Y_wage, X_full).fit()
modelo_lwage = sm.OLS(Y_lwage, X_withcats).fit()

# Resultados con errores robustos (HC3) para el modelo logarítmico
modelo_lwage_rob = modelo_lwage.get_robustcov_results(cov_type='HC3')

print("\\n=== MODELO BASE (wage ~ educ + exper) ===")
print(modelo_base.summary())

print("\\n=== MODELO AMPLIADO (wage ~ educ + exper + tenure + female + controls) ===")
print(modelo_full.summary())

print("\\n=== MODELO (log(wage) + controles categóricos) - errores robustos HC3 ===")
print(modelo_lwage_rob.summary())

# Predicción ejemplo (para el modelo base)
nuevo_empleado = [1, 16, 5]  # const=1, educ=16 años, exper=5 años
salario_predicho = modelo_base.predict(nuevo_empleado)

print("\\nPREDICCIÓN PUNTUAL (modelo base):")
print("Empleado con 16 años de educación y 5 años de experiencia")
print(f"Salario predicho por hora: ${salario_predicho[0]:.2f}")

print("\\n--- INTERPRETACIÓN DE COEFICIENTES (resumen) ---")
print("- 'educ': cambio en $/h por año adicional de educación (ceteris paribus).")
print("- 'exper': cambio en $/h por año adicional de experiencia (ceteris paribus).")
print("- 'tenure': efecto del tiempo con el mismo empleador (capital humano específico).")
print("- 'female': diferencia promedio de salario por género (control importante para estudios de brecha salarial).")
print("- Modelo logarítmico ('lwage'): interpretación en porcentajes y resistencia a heterocedasticidad.")

# --- Guardar salida en Markdown ---
out_dir = Path(__file__).resolve().parent / 'reports'
out_dir.mkdir(parents=True, exist_ok=True)
md_file = out_dir / 'EJERCICIO_3_informe.md'
now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

with md_file.open('w', encoding='utf-8') as f:
	f.write(f"# Informe - EJERCICIO 3: Modelo salarios (sector informática)\n\n")
	f.write(f"Fecha: {now}\n\n")
	f.write("## Modelo base (wage ~ educ + exper)\n\n")
	f.write("```")
	f.write(modelo_base.summary().as_text())
	f.write("```")
	f.write("\n\n")

	f.write("## Modelo ampliado (wage ~ educ + exper + tenure + female + controles)\n\n")
	f.write("```")
	f.write(modelo_full.summary().as_text())
	f.write("```")
	f.write("\n\n")

	f.write("## Modelo log(wage) con controles categóricos (errores robustos HC3)\n\n")
	# modelo_lwage_rob.summary() devuelve objeto con as_text en .summary()
	try:
		f.write("```")
		f.write(modelo_lwage_rob.summary().as_text())
		f.write("```")
	except Exception:
		# fallback: plain str
		f.write("```")
		f.write(str(modelo_lwage_rob))
		f.write("```")

	f.write("\n\n---\n")
	f.write(f"Predicción ejemplo (modelo base): {salario_predicho[0]:.2f} $/h para 16 años educ & 5 años exper\n")

print(f"Informe guardado en: {md_file}")
