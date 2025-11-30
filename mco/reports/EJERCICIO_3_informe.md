# Informe - EJERCICIO 3: Modelo salarios (sector informática)

Fecha: 2025-11-29 13:47:54

## Modelo base (wage ~ educ + exper)

```                            OLS Regression Results                            
==============================================================================
Dep. Variable:                   wage   R-squared:                       0.225
Model:                            OLS   Adj. R-squared:                  0.222
Method:                 Least Squares   F-statistic:                     75.99
Date:                Sat, 29 Nov 2025   Prob (F-statistic):           1.07e-29
Time:                        13:47:54   Log-Likelihood:                -1366.0
No. Observations:                 526   AIC:                             2738.
Df Residuals:                     523   BIC:                             2751.
Df Model:                           2                                         
Covariance Type:            nonrobust                                         
==============================================================================
                 coef    std err          t      P>|t|      [0.025      0.975]
------------------------------------------------------------------------------
const         -3.3905      0.767     -4.423      0.000      -4.896      -1.885
educ           0.6443      0.054     11.974      0.000       0.539       0.750
exper          0.0701      0.011      6.385      0.000       0.049       0.092
==============================================================================
Omnibus:                      196.872   Durbin-Watson:                   1.820
Prob(Omnibus):                  0.000   Jarque-Bera (JB):              727.160
Skew:                           1.715   Prob(JB):                    1.26e-158
Kurtosis:                       7.627   Cond. No.                         130.
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.```

## Modelo ampliado (wage ~ educ + exper + tenure + female + controles)

```                            OLS Regression Results                            
==============================================================================
Dep. Variable:                   wage   R-squared:                       0.382
Model:                            OLS   Adj. R-squared:                  0.373
Method:                 Least Squares   F-statistic:                     39.99
Date:                Sat, 29 Nov 2025   Prob (F-statistic):           1.40e-49
Time:                        13:47:54   Log-Likelihood:                -1306.4
No. Observations:                 526   AIC:                             2631.
Df Residuals:                     517   BIC:                             2669.
Df Model:                           8                                         
Covariance Type:            nonrobust                                         
==============================================================================
                 coef    std err          t      P>|t|      [0.025      0.975]
------------------------------------------------------------------------------
const         -2.3119      0.783     -2.952      0.003      -3.850      -0.773
educ           0.5427      0.053     10.314      0.000       0.439       0.646
exper          0.0237      0.012      1.950      0.052      -0.000       0.048
tenure         0.1342      0.021      6.391      0.000       0.093       0.175
female        -1.7851      0.265     -6.742      0.000      -2.305      -1.265
nonwhite      -0.1112      0.424     -0.262      0.793      -0.944       0.721
married        0.5443      0.294      1.850      0.065      -0.034       1.122
numdep         0.1590      0.108      1.471      0.142      -0.053       0.371
smsa           0.9290      0.295      3.148      0.002       0.349       1.509
==============================================================================
Omnibus:                      191.297   Durbin-Watson:                   1.828
Prob(Omnibus):                  0.000   Jarque-Bera (JB):              751.446
Skew:                           1.633   Prob(JB):                    6.69e-164
Kurtosis:                       7.860   Cond. No.                         154.
==============================================================================

Notes:
[1] Standard Errors assume that the covariance matrix of the errors is correctly specified.```

## Modelo log(wage) con controles categóricos (errores robustos HC3)

```                            OLS Regression Results                            
==============================================================================
Dep. Variable:                  lwage   R-squared:                       0.511
Model:                            OLS   Adj. R-squared:                  0.497
Method:                 Least Squares   F-statistic:                     36.81
Date:                Sat, 29 Nov 2025   Prob (F-statistic):           2.89e-68
Time:                        13:47:54   Log-Likelihood:                -225.41
No. Observations:                 526   AIC:                             480.8
Df Residuals:                     511   BIC:                             544.8
Df Model:                          14                                         
Covariance Type:                  HC3                                         
==============================================================================
                 coef    std err          t      P>|t|      [0.025      0.975]
------------------------------------------------------------------------------
const          0.8526      0.132      6.448      0.000       0.593       1.112
educ           0.0516      0.009      5.473      0.000       0.033       0.070
exper          0.0022      0.002      1.481      0.139      -0.001       0.005
tenure         0.0131      0.003      4.064      0.000       0.007       0.019
female        -0.2638      0.038     -6.928      0.000      -0.339      -0.189
nonwhite       0.0029      0.060      0.049      0.961      -0.114       0.120
married        0.1021      0.039      2.603      0.010       0.025       0.179
numdep         0.0035      0.013      0.263      0.792      -0.022       0.029
smsa           0.1589      0.041      3.871      0.000       0.078       0.240
profocc        0.2104      0.049      4.265      0.000       0.113       0.307
clerocc        0.0061      0.052      0.116      0.908      -0.097       0.109
servocc       -0.1575      0.053     -3.000      0.003      -0.261      -0.054
construc       0.0037      0.087      0.043      0.966      -0.167       0.174
trade         -0.2446      0.039     -6.225      0.000      -0.322      -0.167
services      -0.2301      0.072     -3.210      0.001      -0.371      -0.089
==============================================================================
Omnibus:                       16.142   Durbin-Watson:                   1.873
Prob(Omnibus):                  0.000   Jarque-Bera (JB):               29.303
Skew:                           0.171   Prob(JB):                     4.34e-07
Kurtosis:                       4.105   Cond. No.                         178.
==============================================================================

Notes:
[1] Standard Errors are heteroscedasticity robust (HC3)```

---
Predicción ejemplo (modelo base): 7.27 $/h para 16 años educ & 5 años exper
