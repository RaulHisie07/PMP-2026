import arviz as az
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import pymc as pm

date = pd.read_csv("auto-mpg.csv")
date = date[["horsepower", "mpg"]]
date["horsepower"] = pd.to_numeric(date["horsepower"], errors="coerce")
date["mpg"] = pd.to_numeric(date["mpg"], errors="coerce")
print("Valori lipsa:")
print(date.isna().sum())
date = date.dropna()
print("Numar de observatii ramase:", len(date))

putere = date["horsepower"].values
consum = date["mpg"].values

plt.scatter(putere, consum)
plt.xlabel("horsepower")
plt.ylabel("mpg")
plt.title("Relatia dintre putere si mpg")
plt.show()

putere_medie = putere.mean()
putere_centrata = putere - putere_medie

with pm.Model() as model:
    alpha_centrat = pm.Normal("alpha_centrat", mu=25, sigma=10)
    beta = pm.Normal("beta", mu=0, sigma=1)
    sigma = pm.HalfNormal("sigma", sigma=10)
    medie = alpha_centrat + beta * putere_centrata
    pm.Normal("y", mu=medie, sigma=sigma, observed=consum)
    rezultat = pm.sample(2000, tune=1000, chains=4, cores=1, random_seed=42)

print(az.summary(rezultat, var_names=["alpha_centrat", "beta", "sigma"]))
az.plot_trace(rezultat, var_names=["alpha_centrat", "beta", "sigma"])
plt.show()

alpha_centrat_es = rezultat.posterior["alpha_centrat"].values.flatten()
beta_es = rezultat.posterior["beta"].values.flatten()
sigma_es = rezultat.posterior["sigma"].values.flatten()
alpha_es = alpha_centrat_es - beta_es * putere_medie

print("alpha: medie =", alpha_es.mean(), "HDI 95% =", az.hdi(alpha_es, 0.95))
print("beta: medie =", beta_es.mean(), "HDI 95% =", az.hdi(beta_es, 0.95))
print("sigma: medie =", sigma_es.mean(), "HDI 95% =", az.hdi(sigma_es, 0.95))
print("P(beta < 0) =", np.mean(beta_es < 0))

grila = np.linspace(putere.min(), putere.max(), 100)
generator = np.random.default_rng(42)

media_jos = []
media_sus = []
predictie_jos = []
predictie_sus = []

for x in grila:
    media_x = alpha_es + beta_es * x
    predictie_x = generator.normal(media_x, sigma_es)
    interval_medie = az.hdi(media_x, 0.95)
    interval_predictie = az.hdi(predictie_x, 0.95)
    media_jos.append(interval_medie[0])
    media_sus.append(interval_medie[1])
    predictie_jos.append(interval_predictie[0])
    predictie_sus.append(interval_predictie[1])

dreapta = alpha_es.mean() + beta_es.mean() * grila

plt.scatter(putere, consum, s=10)
plt.plot(grila, dreapta, color="red", label="dreapta de regresie")
plt.fill_between(grila, media_jos, media_sus, color="red", alpha=0.3, label="HDI 95% medie")
plt.xlabel("horsepower")
plt.ylabel("mpg")
plt.legend()
plt.show()

plt.scatter(putere, consum, s=10)
plt.plot(grila, dreapta, color="red", label="dreapta de regresie")
plt.fill_between(grila, predictie_jos, predictie_sus, color="gray", alpha=0.3, label="HDI 95% predictie")
plt.fill_between(grila, media_jos, media_sus, color="red", alpha=0.4, label="HDI 95% medie")
plt.xlabel("horsepower")
plt.ylabel("mpg")
plt.legend()
plt.show()

reziduuri = consum - (alpha_es.mean() + beta_es.mean() * putere)

plt.scatter(putere, reziduuri, s=10)
plt.axhline(0, color="red")
plt.xlabel("horsepower")
plt.ylabel("reziduu")
plt.title("Reziduuri")
plt.show()
