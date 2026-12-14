EXERCITIUL 1

Prior: p_i ~ Beta(2, 2)
Date: K_i ~ Binomial(n_i, p_i)

Posterior:
f(p_i | k_i) ~ verosimilitate x prior
             ~ p_i^k_i (1-p_i)^(n_i-k_i) x p_i^(2-1) (1-p_i)^(2-1)
             = p_i^(k_i+1) (1-p_i)^(n_i-k_i+1)
=> p_i | k_i ~ Beta(a_i, b_i), cu a_i = 2 + k_i, b_i = 2 + n_i - k_i

Media: E[p_i] = a_i / (a_i + b_i) = (k_i + 2) / (n_i + 4)
Varianta: Var(p_i) = E[p_i] (1 - E[p_i]) / (a_i + b_i + 1)

b) si c)

Ziua 1: a = 2+10 = 12, b = 2+100-10 = 92
  E = 12/104 = 0.1154
  Var = 0.1154 x 0.8846 / 105 = 0.1021/105 = 0.000972
  frecventa = 10/100 = 0.1000

Ziua 2: a = 2+15 = 17, b = 2+120-15 = 107
  E = 17/124 = 0.1371
  Var = 0.1371 x 0.8629 / 125 = 0.1183/125 = 0.000946
  frecventa = 15/120 = 0.1250

Ziua 3: a = 2+20 = 22, b = 2+150-20 = 132
  E = 22/154 = 0.1429
  Var = 0.1429 x 0.8571 / 155 = 0.1224/155 = 0.000790
  frecventa = 20/150 = 0.1333

Ziua 4: a = 2+5 = 7, b = 2+90-5 = 87
  E = 7/94 = 0.0745
  Var = 0.0745 x 0.9255 / 95 = 0.0689/95 = 0.000726
  frecventa = 5/90 = 0.0556

Ziua 5: a = 2+25 = 27, b = 2+200-25 = 177
  E = 27/204 = 0.1324
  Var = 0.1324 x 0.8676 / 205 = 0.1148/205 = 0.000560
  frecventa = 25/200 = 0.1250

Ziua 6: a = 2+12 = 14, b = 2+110-12 = 100
  E = 14/114 = 0.1228
  Var = 0.1228 x 0.8772 / 115 = 0.1077/115 = 0.000937
  frecventa = 12/110 = 0.1091

Ziua 7: a = 2+18 = 20, b = 2+130-18 = 114
  E = 20/134 = 0.1493
  Var = 0.1493 x 0.8507 / 135 = 0.1270/135 = 0.000941
  frecventa = 18/130 = 0.1385

Rata medie:
E[p_mean] = (0.1154+0.1371+0.1429+0.0745+0.1324+0.1228+0.1493) / 7
          = 0.8744 / 7 = 0.1249

Zilele sunt independente, deci:
Var(p_mean) = (1/49) x suma Var(p_i)
suma = 0.000972+0.000946+0.000790+0.000726+0.000560+0.000937+0.000941 = 0.005872
Var(p_mean) = 0.005872/49 = 0.000120
abatere = radical(0.000120) = 0.0110
Interval 95% aproximativ (cu normala):
0.1249 +- 1.96 x 0.0110 = [0.103, 0.146]

Observatie: mediile a posteriori sunt mai mari decat frecventele (priorul are media 0.5).
Probabilitatea ca ziua 4 sa fie minima am estimat-o din esantioane (cod): aprox. 0.745.

d) Rata ponderata

suma n_i = 100+120+150+90+200+110+130 = 900

n_i x E[p_i]:
100 x 0.1154 = 11.54
120 x 0.1371 = 16.45
150 x 0.1429 = 21.44
 90 x 0.0745 =  6.71
200 x 0.1324 = 26.48
110 x 0.1228 = 13.51
130 x 0.1493 = 19.41
suma = 115.54

E[p_w] = 115.54 / 900 = 0.1284

p_mean: fiecare zi are ponderea 1/7.
p_w: ziua i are ponderea n_i/900.
p_w > p_mean deoarece ziua 4 (rata mica) are putini vizitatori, deci conteaza mai putin.

e) Predictie pentru m = 150 vizitatori

Y | p7 ~ Binomial(150, p7), p7 ~ Beta(20, 114)

E[Y] = 150 x E[p7] = 150 x 0.1493 = 22.39

Var(Y) = E[Var(Y|p7)] + Var(E[Y|p7])
       = 150 x (E[p7] - E[p7^2]) + 150^2 x Var(p7)

E[p7^2] = Var(p7) + E[p7]^2 = 0.000941 + 0.022277 = 0.023218
E[p7] - E[p7^2] = 0.149254 - 0.023218 = 0.126036
150 x 0.126036 = 18.91
22500 x 0.000941 = 21.16
Var(Y) = 18.91 + 21.16 = 40.07
abatere = radical(40.07) = 6.33

P(Y >= 20), aproximare normala cu corectie de continuitate:
z = (19.5 - 22.39) / 6.33 = -2.89 / 6.33 = -0.46
P(Y >= 20) = P(Z >= -0.46) = P(Z <= 0.46) = 0.677

(din simulare: 0.66, valori apropiate)


EXERCITIUL 2

Prior pentru rate: lambda_j ~ Exponential(beta), beta = 1/media
suma tuturor valorilor = 15226, nr. de minute = 1200
media = 15226/1200 = 12.688
beta = 1/12.688 = 0.0788

Exponential(beta) = Gamma(1, beta)

Daca fixam momentele de schimbare, pentru un interval cu N minute si suma S:
f(lambda | date) ~ lambda^S x e^(-N lambda) x e^(-beta lambda)
                 = lambda^S x e^(-(N + beta) lambda)
=> lambda | date ~ Gamma(1 + S, beta + N)
media = (1 + S) / (beta + N)
modul = S / (beta + N)

Folosim modurile obtinute din cod: tau1 = 186, tau2 = 253, tau3 = 722, tau4 = 893

Interval 1: t = 1..185, N = 185, S = 2261
  media = 2262 / 185.079 = 12.22
  modul = 2261 / 185.079 = 12.22

Interval 2: t = 186..252, N = 67, S = 1209
  media = 1210 / 67.079 = 18.04
  modul = 1209 / 67.079 = 18.02

Interval 3: t = 253..721, N = 469, S = 6085
  media = 6086 / 469.079 = 12.97
  modul = 6085 / 469.079 = 12.97

Interval 4: t = 722..892, N = 171, S = 2538
  media = 2539 / 171.079 = 14.84
  modul = 2538 / 171.079 = 14.84

Interval 5: t = 893..1200, N = 308, S = 3133
  media = 3134 / 308.079 = 10.17
  modul = 3133 / 308.079 = 10.17

Valorile sunt apropiate de cele din PyMC. Diferentele apar deoarece in PyMC momentele de schimbare nu sunt fixe.

Conversia in ore (t = minute de la 4:00):
186 = 3 x 60 + 6   => 4:00 + 3h06 = 7:06
253 = 4 x 60 + 13  => 4:00 + 4h13 = 8:13
722 = 12 x 60 + 2  => 4:00 + 12h02 = 16:02
893 = 14 x 60 + 53 => 4:00 + 14h53 = 18:53

Sensul schimbarilor:
12.22 < 18.04 (creste), 18.04 > 12.97 (scade), 12.97 < 14.84 (creste), 14.84 > 10.17 (scade)
