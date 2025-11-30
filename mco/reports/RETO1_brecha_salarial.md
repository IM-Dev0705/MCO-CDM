# RETO 1 — Análisis de brecha salarial por género

Fecha: 2025-11-29 13:47:54

## Resumen del modelo:

```
                            OLS Regression Results                            
==============================================================================
Dep. Variable:                   wage   R-squared:                       0.309
Model:                            OLS   Adj. R-squared:                  0.305
Method:                 Least Squares   F-statistic:                     77.92
Date:                Sat, 29 Nov 2025   Prob (F-statistic):           1.15e-41
Time:                        13:47:54   Log-Likelihood:                -1335.7
No. Observations:                 526   AIC:                             2679.
Df Residuals:                     522   BIC:                             2697.
Df Model:                           3                                         
Covariance Type:            nonrobust                                         
==============================================================================
                 coef    std err          t      P>|t|      [0.025      0.975]
------------------------------------------------------------------------------
const         -1.7345      0.754     -2.302      0.022      -3.215      -0.254
educ           0.6026      0.051     11.788      0.000       0.502       0.703
exper          0.0642      0.010      6.177      0.000       0.044       0.085
female        -2.1555      0.270     -7.974      0.000      -2.687      -1.624
==============================================================================
Omnibus:                      198.657   Durbin-Watson:                   1.814
Prob(Omnibus):                  0.000   Jarque-Bera (JB):              785.181
Skew:                           1.702   Prob(JB):                    3.16e-171
Kurtosis:                       7.923   Cond. No.                         136.
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
```

## Interpretación clave:

Coeficiente female: -2.1555  
P-valor female: 0.000000  

Manteniendo educación y experiencia constantes, las mujeres ganan en promedio $2.16 menos por hora que los hombres.
