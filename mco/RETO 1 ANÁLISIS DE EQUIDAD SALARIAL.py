import wooldridge as wd
import statsmodels.api as sm
import pandas as pd
from pathlib import Path
from datetime import datetime

# 1. Cargar datos
df = wd.data('wage1')

# 2. Crear el modelo de regresión
# Modelo: wage = β₀ + β₁*educ + β₂*exper + β₃*female
X = df[['educ', 'exper', 'female']]
y = df['wage']
X = sm.add_constant(X) # Añadir la constante (intercepto)

modelo_brecha = sm.OLS(y, X).fit()

# 3. Mostrar resultados e interpretar
print("=== ANÁLISIS DE BRECHA SALARIAL POR GÉNERO ===")
print(modelo_brecha.summary())

# Interpretación del coeficiente 'female'
coef_female = modelo_brecha.params['female']
p_value_female = modelo_brecha.pvalues['female']

print("\\n--- INTERPRETACIÓN DEL RETO ---")
print(f"El coeficiente para 'female' es: {coef_female:.2f}")
print(f"El p-valor asociado es: {p_value_female:.4f}")

print("\\nConclusión:")
if p_value_female < 0.05:
    print("El coeficiente de 'female' es estadísticamente significativo.")
    if coef_female < 0:
        print(f"Manteniendo constantes la educación y la experiencia, las mujeres ganan en promedio ${-coef_female:.2f} menos por hora que los hombres.")
    else:
        print(f"Manteniendo constantes la educación y la experiencia, las mujeres ganan en promedio ${coef_female:.2f} más por hora que los hombres.")
else:
    print("El coeficiente de 'female' no es estadísticamente significativo, por lo que no hay evidencia de una brecha salarial en este modelo.")

# === Guardar informe en Markdown ===
out_dir = Path(__file__).resolve().parent / 'reports'
out_dir.mkdir(parents=True, exist_ok=True)
md_file = out_dir / 'RETO1_brecha_salarial.md'
now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

with md_file.open('w', encoding='utf-8') as f:
    f.write('# RETO 1 — Análisis de brecha salarial por género\n\n')
    f.write(f'Fecha: {now}\n\n')
    f.write('## Resumen del modelo:\n\n')
    f.write('```\n')
    f.write(modelo_brecha.summary().as_text())
    f.write('\n```\n\n')
    f.write('## Interpretación clave:\n\n')
    f.write(f'Coeficiente female: {coef_female:.4f}  \n')
    f.write(f'P-valor female: {p_value_female:.6f}  \n\n')
    if p_value_female < 0.05:
        if coef_female < 0:
            f.write(f'Manteniendo educación y experiencia constantes, las mujeres ganan en promedio ${-coef_female:.2f} menos por hora que los hombres.\n')
        else:
            f.write(f'Manteniendo educación y experiencia constantes, las mujeres ganan en promedio ${coef_female:.2f} más por hora que los hombres.\n')
    else:
        f.write('No hay evidencia estadísticamente significativa de una diferencia de salario por género en este modelo.\n')

print(f"Informe guardado en: {md_file}")

