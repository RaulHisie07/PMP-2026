import arviz as az
import matplotlib.pyplot as plt
import numpy as np
import pymc as pm

publicitate = np.array([1.5, 2.0, 2.3, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0,
                        6.5, 7.0, 7.5, 8.0, 8.5, 9.0, 9.5, 10.0, 10.5, 11.0])
venit = np.array([5.2, 6.8, 7.5, 8.0, 9.0, 10.2, 11.5, 12.0, 13.5, 14.0,
                  15.0, 15.5, 16.2, 17.0, 18.0, 18.5, 19.5, 20.0, 21.0, 22.0])

plt.scatter(publicitate, venit)
plt.xlabel("publicitate (mii dolari)")
plt.ylabel("venit (mii dolari)")
plt.title("Publicitate si venituri")
plt.show()

publicitate_medie = publicitate.mean()
publicitate_centrata = publicitate - publicitate_medie

with pm.Model() as model:
    alpha_centrat = pm.Normal("alpha_centrat", mu=15, sigma=10)
    beta = pm.Normal("beta", mu=0, sigma=5)
    sigma = pm.HalfNormal("sigma", sigma=5)
    medie = alpha_centrat + beta * publicitate_centrata
    pm.Normal("y", mu=medie, sigma=sigma, observed=venit)
    rezultat = pm.sample(2000, tune=1000, chains=4, cores=1, random_seed=42)

print(az.summary(rezultat, var_names=["alpha_centrat", "beta", "sigma"]))
az.plot_trace(rezultat, var_names=["alpha_centrat", "beta", "sigma"])
plt.show()

alpha_centrat_es = rezultat.posterior["alpha_centrat"].values.flatten()
beta_es = rezultat.posterior["beta"].values.flatten()
sigma_es = rezultat.posterior["sigma"].values.flatten()
alpha_es = alpha_centrat_es - beta_es * publicitate_medie

print("alpha: medie =", alpha_es.mean(), "HDI 95% =", az.hdi(alpha_es, 0.95))
print("beta: medie =", beta_es.mean(), "HDI 95% =", az.hdi(beta_es, 0.95))
print("sigma: medie =", sigma_es.mean(), "HDI 95% =", az.hdi(sigma_es, 0.95))

print("P(beta > 1.5) =", np.mean(beta_es > 1.5))

generator = np.random.default_rng(42)

venit_mediu_8 = alpha_es + beta_es * 8
venit_viitor_8 = generator.normal(venit_mediu_8, sigma_es)
print("Buget 8: venit mediu =", venit_mediu_8.mean(), "HDI 95% =", az.hdi(venit_mediu_8, 0.95))
print("Buget 8: venit viitor =", venit_viitor_8.mean(), "HDI 95% =", az.hdi(venit_viitor_8, 0.95))
print("P(venit viitor > 17) =", np.mean(venit_viitor_8 > 17))

plt.hist(venit_mediu_8, bins=50, density=True, alpha=0.6, label="venit mediu")
plt.hist(venit_viitor_8, bins=50, density=True, alpha=0.6, label="venit viitor")
plt.xlabel("venit (mii dolari)")
plt.legend()
plt.show()

r_patrat = []
for i in range(len(beta_es)):
    valori_estimate = alpha_es[i] + beta_es[i] * publicitate
    varianta_model = np.var(valori_estimate)
    r_patrat.append(varianta_model / (varianta_model + sigma_es[i] ** 2))
r_patrat = np.array(r_patrat)

print("R2: medie =", r_patrat.mean(), "HDI 95% =", az.hdi(r_patrat, 0.95))
plt.hist(r_patrat, bins=50)
plt.xlabel("R2")
plt.show()

venit_mediu_15 = alpha_es + beta_es * 15
venit_viitor_15 = generator.normal(venit_mediu_15, sigma_es)
print("Buget 15: venit mediu =", venit_mediu_15.mean(), "HDI 95% =", az.hdi(venit_mediu_15, 0.95))
print("Buget 15: venit viitor =", venit_viitor_15.mean(), "HDI 95% =", az.hdi(venit_viitor_15, 0.95))
