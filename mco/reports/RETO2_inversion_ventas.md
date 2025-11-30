# RETO 2 — Inversión en I+D y Ventas

Fecha: 2025-11-29 13:48:23

## Resumen del modelo (sales ~ rd)

```
                            OLS Regression Results                            
==============================================================================
Dep. Variable:                  sales   R-squared:                       0.902
Model:                            OLS   Adj. R-squared:                  0.898
Method:                 Least Squares   F-statistic:                     275.3
Date:                Sat, 29 Nov 2025   Prob (F-statistic):           1.17e-16
Time:                        13:48:23   Log-Likelihood:                -293.68
No. Observations:                  32   AIC:                             591.4
Df Residuals:                      30   BIC:                             594.3
Df Model:                           1                                         
Covariance Type:            nonrobust                                         
==============================================================================
                 coef    std err          t      P>|t|      [0.025      0.975]
------------------------------------------------------------------------------
const        385.9569    474.327      0.814      0.422    -582.748    1354.662
rd            22.1957      1.338     16.591      0.000      19.464      24.928
==============================================================================
Omnibus:                        8.374   Durbin-Watson:                   2.161
Prob(Omnibus):                  0.015   Jarque-Bera (JB):               15.612
Skew:                           0.069   Prob(JB):                     0.000407
Kurtosis:                       6.419   Cond. No.                         393.
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.
```

## Gráfico

![I+D vs Ventas](reports/images/reporte_reto2_rd_vs_sales.png)

## Predicciones para niveles de inversión

- Inversión $10M → Ventas estimadas: $607.91M
- Inversión $50M → Ventas estimadas: $1495.74M
- Inversión $100M → Ventas estimadas: $2605.52M
- Inversión $200M → Ventas estimadas: $4825.09M

## Conclusión

El gráfico y las predicciones sugieren una relación lineal positiva entre inversión en I+D y ventas, por lo que mayores inversiones en I+D se asocian con mayores ventas en este dataset.
