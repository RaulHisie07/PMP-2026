# Tema 9 - Regresie liniară Bayesiană

## Exercițiul 1

### a) Datele

În coloana horsepower sunt 6 valori lipsă. Am eliminat acele rânduri și au rămas 392 de observații din 398.

Din grafic se vede că, atunci când puterea crește, mpg scade. Dependența este deci negativă. Ea nu pare perfect liniară, ci seamănă cu o curbă: scade repede la puteri mici și mai încet la puteri mari.

### b) Modelul și distribuțiile a priori

Am centrat predictorul (am scăzut media din fiecare x), ca eșantionarea să meargă mai ușor:

```latex
Y_i \sim \mathcal{N}(\alpha_c + \beta (x_i - \bar{x}), \sigma^2)
```

- α\_c \~ N(25, 10²): reprezintă mpg pentru o mașină cu putere medie. Valorile între 5 și 45 sunt plauzibile.
- β \~ N(0, 1): nu presupun dinainte semnul pantei. O schimbare de peste 2 mpg pentru un singur cal putere ar fi nerealistă.
- σ \~ HalfNormal(10): abaterea standard trebuie să fie pozitivă.

Pentru a reveni la interceptul inițial:

```latex
\alpha = \alpha_c - \beta \bar{x}
```

Convergență: r\_hat = 1.00 pentru toți parametrii, ESS are valori de ordinul miilor, iar în trace plot cele 4 lanțuri se suprapun. Deci lanțurile au convergat.

### c) Rezultate

| Parametru | Medie a posteriori | HDI 95% |
| --- | --- | --- |
| α | 39.93 | \[38.54, 41.33\] |
| β | -0.158 | \[-0.171, -0.146\] |
| σ | 4.92 | \[4.59, 5.29\] |

P(β < 0 | D) ≈ 1. Toate eșantioanele lui β sunt negative, deci este practic sigur că mpg scade când puterea crește. La un cal putere în plus, mpg mediu scade cu aproximativ 0.158. La 10 cai putere în plus, scade cu aproximativ 1.58.

### d), e) Cele două benzi

Banda pentru α + βx arată incertitudinea despre **media** mpg la o putere dată. Ea este îngustă, pentru că avem multe date.

Banda predictivă arată unde poate fi mpg pentru **o singură mașină nouă**. Pe lângă incertitudinea parametrilor, include și zgomotul σ, de aceea este mult mai lată.

Ambele benzi sunt puțin mai late la capete, unde x este departe de medie (se vede mai ales la banda mediei).

### f) Adecvarea modelului

- Reziduurile nu sunt împrăștiate aleator în jurul lui 0. Sunt mai mult pozitive la puteri mici, negative la mijloc și din nou pozitive la puteri mari. Forma de U arată că relația nu este liniară.
- Împrăștierea nu este aceeași peste tot: la puteri mici reziduurile sunt mai dispersate. Modelul presupune însă un σ constant.
- Banda predictivă coboară sub 0 la puteri mari, ceea ce nu are sens pentru mpg.

Concluzie: modelul liniar descrie bine tendința generală de scădere, dar nu este suficient. Ar fi mai potrivit, de exemplu, un model cu termen pătratic (α + β₁x + β₂x²).

## Exercițiul 2

### a) Modelul

Punctele din grafic sunt aproape pe o dreaptă crescătoare.

```latex
Y_i \sim \mathcal{N}(\alpha + \beta x_i, \sigma^2)
```

În cod am folosit x centrat, cu α\_c = α + β·x̄:

- α\_c \~ N(15, 10²): venitul într-o săptămână cu buget mediu, în mii de dolari, cu o incertitudine mare.
- β \~ N(0, 5²): panta poate fi pozitivă sau negativă, nu impun un rezultat.
- σ \~ HalfNormal(5): efectul factorilor care nu sunt în model, obligatoriu pozitiv.

### b) Estimare pe foaie

Distribuțiile a priori sunt largi, deci mediile a posteriori trebuie să fie apropiate de valorile obținute prin metoda celor mai mici pătrate.

Sumele, pentru n = 20:

```latex
\sum x_i = 124.8, \quad \sum y_i = 280.4, \quad \sum x_i^2 = 946.54
```

```latex
\sum x_i y_i = 2035.7, \quad \sum y_i^2 = 4421.26
```

Mediile:

```latex
\bar{x} = \frac{124.8}{20} = 6.24, \quad \bar{y} = \frac{280.4}{20} = 14.02
```

```latex
S_{xx} = \sum x_i^2 - n\bar{x}^2 = 946.54 - 20 \cdot 38.9376 = 946.54 - 778.752 = 167.788
```

```latex
S_{xy} = \sum x_i y_i - n\bar{x}\bar{y} = 2035.7 - 20 \cdot 6.24 \cdot 14.02 = 2035.7 - 1749.696 = 286.004
```

```latex
S_{yy} = \sum y_i^2 - n\bar{y}^2 = 4421.26 - 20 \cdot 196.5604 = 4421.26 - 3931.208 = 490.052
```

Panta și interceptul:

```latex
\beta = \frac{S_{xy}}{S_{xx}} = \frac{286.004}{167.788} = 1.7046
```

```latex
\alpha = \bar{y} - \beta\bar{x} = 14.02 - 1.7046 \cdot 6.24 = 14.02 - 10.6367 = 3.3833
```

Suma pătratelor reziduurilor și σ:

```latex
SSE = S_{yy} - \beta S_{xy} = 490.052 - 1.7046 \cdot 286.004 = 490.052 - 487.512 = 2.540
```

```latex
\sigma \approx \sqrt{\frac{SSE}{n-2}} = \sqrt{\frac{2.540}{18}} = \sqrt{0.1411} = 0.376
```

| Parametru | Pe foaie | PyMC, medie | PyMC, HDI 95% |
| --- | --- | --- | --- |
| α | 3.383 | 3.386 | \[2.97, 3.82\] |
| β | 1.705 | 1.704 | \[1.64, 1.77\] |
| σ | 0.376 | 0.407 | \[0.28, 0.56\] |

Interpretarea pantei: la 1000 de dolari în plus pentru publicitate, venitul mediu săptămânal este cu aproximativ 1704 dolari mai mare.

### c) P(β > 1.5)

1000 de dolari înseamnă o unitate în x, iar 1500 de dolari înseamnă 1.5 unități în y. Deci căutăm P(β > 1.5).

Aproximăm β cu o distribuție normală. Abaterea ei standard este:

```latex
SE_\beta = \frac{\sigma}{\sqrt{S_{xx}}} = \frac{0.376}{\sqrt{167.788}} = \frac{0.376}{12.953} = 0.029
```

```latex
P(\beta > 1.5) = P\left(Z > \frac{1.5 - 1.705}{0.029}\right) = P(Z > -7.07) \approx 1
```

PyMC dă tot 1. Este practic sigur că panta depășește 1.5.

### d) Buget de 8000 de dolari (x = 8)

Venitul mediu:

```latex
\mu = 3.383 + 1.705 \cdot 8 = 3.383 + 13.640 = 17.023
```

Abaterea pentru venitul mediu:

```latex
SE_\mu = \sigma\sqrt{\frac{1}{n} + \frac{(8-\bar{x})^2}{S_{xx}}} = 0.376\sqrt{0.05 + \frac{3.0976}{167.788}} = 0.376\sqrt{0.0685} = 0.098
```

```latex
17.023 \pm 1.96 \cdot 0.098 = [16.83, 17.22]
```

Pentru o săptămână viitoare se adaugă și zgomotul (acel 1 de sub radical):

```latex
SE_{pred} = 0.376\sqrt{1 + 0.0685} = 0.376 \cdot 1.0337 = 0.389
```

```latex
17.023 \pm 1.96 \cdot 0.389 = [16.26, 17.79]
```

```latex
P(Y > 17) = P\left(Z > \frac{17 - 17.023}{0.389}\right) = P(Z > -0.06) = 0.52
```

PyMC: venit mediu \[16.80, 17.24\], venit viitor \[16.16, 17.88\], P(Y > 17) = 0.516.

Intervalul predictiv este cam de 4 ori mai lat decât cel pentru medie. Deși media este puțin peste 17, șansa ca într-o anumită săptămână să depășim 17000 de dolari este doar de aproximativ 50%.

### e) Coeficientul R²

Varianța valorilor α + βxᵢ este:

```latex
Var_i(\alpha + \beta x_i) = \beta^2 \cdot \frac{S_{xx}}{n} = 1.705^2 \cdot \frac{167.788}{20} = 2.907 \cdot 8.389 = 24.39
```

```latex
R^2 = \frac{24.39}{24.39 + 0.376^2} = \frac{24.39}{24.39 + 0.141} = \frac{24.39}{24.531} = 0.994
```

PyMC: medie 0.993, HDI 95% \[0.988, 0.997\]. Aproximativ 99% din variația venitului este explicată de relația liniară cu publicitatea, restul fiind zgomot. Asta nu demonstrează că publicitatea este cauza creșterii.

### f) Buget de 15000 de dolari (x = 15)

```latex
\mu = 3.383 + 1.705 \cdot 15 = 3.383 + 25.575 = 28.958
```

```latex
\frac{(15 - 6.24)^2}{167.788} = \frac{76.7376}{167.788} = 0.457
```

```latex
SE_\mu = 0.376\sqrt{0.05 + 0.457} = 0.376 \cdot 0.712 = 0.268
```

```latex
28.958 \pm 1.96 \cdot 0.268 = [28.43, 29.48]
```

```latex
SE_{pred} = 0.376\sqrt{1 + 0.507} = 0.376 \cdot 1.228 = 0.462
```

```latex
28.958 \pm 1.96 \cdot 0.462 = [28.05, 29.86]
```

PyMC: venit mediu \[28.38, 29.55\], venit viitor \[27.93, 29.94\].

Intervalele sunt mai late decât la x = 8, pentru că 15 este departe de medie. În plus, datele sunt doar între 1.5 și 11. Nu știm dacă relația rămâne liniară până la 15: publicitatea se poate satura și venitul ar crește mai încet. Intervalele nu includ acest risc, deci predicția trebuie privită cu prudență.
