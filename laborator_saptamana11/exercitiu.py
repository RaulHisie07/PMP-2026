import numpy as np
import pymc as pm

np.random.seed(42)

#a
numar_observatii = 100
experienta = np.random.uniform(0, 20, numar_observatii)

intercept_real = 3000
panta_reala = 450
zgomot_real = 500

eroare = np.random.normal(0, zgomot_real, numar_observatii)
venit_lunar = intercept_real + panta_reala * experienta + eroare

#b 
with pm.Model() as model_regresie:
    alpha = pm.Normal("alpha", mu=2500, sigma=1000)
    beta = pm.Normal("beta", mu=400, sigma=200)
    sigma = pm.HalfNormal("sigma", sigma=1000)
    
    medie_venit = alpha + beta * experienta
    
    venit_observat = pm.Normal("venit_observat", mu=medie_venit, sigma=sigma, observed=venit_lunar)
    
    esantioane = pm.sample(1000, tune=1000, random_seed=42)

rezumat = pm.summary(esantioane, var_names=["alpha", "beta", "sigma"])
print(rezumat)