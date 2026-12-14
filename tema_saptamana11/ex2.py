import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import pymc as pm
import arviz as az
from scipy.stats import gaussian_kde

data = pd.read_csv("traffic.csv")
minutes = data["minute"].values
cars = data["nb. of cars"].values

plt.figure(figsize=(12, 4))
plt.plot(minutes, cars, linewidth=0.8)
plt.xlabel("minute de la ora 4:00")
plt.ylabel("masini pe minut")
plt.savefig("date_observate.png")
plt.close()

rate_prior = 1 / cars.mean()

with pm.Model() as traffic_model:
    lambdas = pm.Exponential("lambdas", rate_prior, shape=5)
    tau1 = pm.DiscreteUniform("tau1", lower=155, upper=205)
    tau2 = pm.DiscreteUniform("tau2", lower=215, upper=265)
    tau3 = pm.DiscreteUniform("tau3", lower=695, upper=745)
    tau4 = pm.DiscreteUniform("tau4", lower=875, upper=925)

    intensity = pm.math.switch(minutes < tau1, lambdas[0],
                pm.math.switch(minutes < tau2, lambdas[1],
                pm.math.switch(minutes < tau3, lambdas[2],
                pm.math.switch(minutes < tau4, lambdas[3], lambdas[4]))))

    y = pm.Poisson("y", mu=intensity, observed=cars)
    trace = pm.sample(10000, tune=5000, chains=4, cores=1, random_seed=42)

print(az.summary(trace))

lambda_samples = trace.posterior["lambdas"].values.reshape(-1, 5)
tau_names = ["tau1", "tau2", "tau3", "tau4"]
tau_samples = []
for name in tau_names:
    tau_samples.append(trace.posterior[name].values.flatten())

plt.figure(figsize=(12, 6))
for i in range(4):
    plt.subplot(2, 2, i + 1)
    values, counts = np.unique(tau_samples[i], return_counts=True)
    plt.bar(values, counts / counts.sum())
    plt.title(tau_names[i])
plt.tight_layout()
plt.savefig("posterior_tau.png")
plt.close()

for i in range(4):
    values, counts = np.unique(tau_samples[i], return_counts=True)
    tau_mode = int(values[counts.argmax()])
    hour = 4 + tau_mode // 60
    minute = tau_mode % 60
    print(tau_names[i], "mod =", tau_mode, "ora", str(hour) + ":" + str(minute).zfill(2))

plt.figure(figsize=(14, 6))
for i in range(5):
    samples = lambda_samples[:, i]
    grid = np.linspace(samples.min(), samples.max(), 500)
    density = gaussian_kde(samples)(grid)
    lambda_mode = grid[density.argmax()]
    interval = az.hdi(samples, 0.95)
    print("lambda", i + 1, "mod =", round(lambda_mode, 3), "media =", round(samples.mean(), 3), "HDI 95% =", np.round(interval, 3))
    plt.subplot(2, 3, i + 1)
    plt.hist(samples, bins=50, density=True)
    plt.title("lambda" + str(i + 1))
plt.tight_layout()
plt.savefig("posterior_lambda.png")
plt.close()

expected_direction = ((lambda_samples[:, 1] > lambda_samples[:, 0]) &
                      (lambda_samples[:, 2] < lambda_samples[:, 1]) &
                      (lambda_samples[:, 3] > lambda_samples[:, 2]) &
                      (lambda_samples[:, 4] < lambda_samples[:, 3]))
print("P(toate schimbarile au sensul anticipat) =", expected_direction.mean())

intensity_samples = np.zeros((len(lambda_samples), len(minutes)))
for j in range(len(minutes)):
    t = minutes[j]
    regime = np.zeros(len(lambda_samples), dtype=int)
    for tau in tau_samples:
        regime = regime + (t >= tau)
    intensity_samples[:, j] = lambda_samples[np.arange(len(lambda_samples)), regime]

intensity_mean = intensity_samples.mean(axis=0)
lower_band = np.zeros(len(minutes))
upper_band = np.zeros(len(minutes))
for j in range(len(minutes)):
    interval = az.hdi(intensity_samples[:, j], 0.95)
    lower_band[j] = interval[0]
    upper_band[j] = interval[1]

plt.figure(figsize=(12, 5))
plt.scatter(minutes, cars, s=6, color="gray", label="date observate")
plt.plot(minutes, intensity_mean, color="red", label="media lambda(t)")
plt.fill_between(minutes, lower_band, upper_band, color="red", alpha=0.3, label="HDI 95%")
plt.xlabel("minute de la ora 4:00")
plt.ylabel("masini pe minut")
plt.legend()
plt.savefig("intensitate.png")
plt.close()

with traffic_model:
    predictions = pm.sample_posterior_predictive(trace, random_seed=42)

simulated = predictions.posterior_predictive["y"].values.reshape(-1, len(minutes))

lower_pred = np.percentile(simulated, 2.5, axis=0)
upper_pred = np.percentile(simulated, 97.5, axis=0)
inside = np.mean((cars >= lower_pred) & (cars <= upper_pred))
print("proportia datelor in intervalul predictiv 95% =", round(inside, 4))
print("media observata =", round(cars.mean(), 3), "media simulata =", round(simulated.mean(), 3))
print("varianta observata =", round(cars.var(), 3), "varianta simulata =", round(simulated.var(axis=1).mean(), 3))
print("maxim observat =", cars.max(), "maxim simulat mediu =", round(simulated.max(axis=1).mean(), 2))
print("minim observat =", cars.min(), "minim simulat mediu =", round(simulated.min(axis=1).mean(), 2))
print("P(varianta simulata >= observata) =", np.mean(simulated.var(axis=1) >= cars.var()))

plt.figure(figsize=(12, 5))
plt.fill_between(minutes, lower_pred, upper_pred, alpha=0.3, label="interval predictiv 95%")
plt.scatter(minutes, cars, s=6, color="black", label="date observate")
plt.xlabel("minute de la ora 4:00")
plt.ylabel("masini pe minut")
plt.legend()
plt.savefig("predictiv_timp.png")
plt.close()

plt.figure(figsize=(8, 5))
bins = np.arange(0, 36) - 0.5
plt.hist(cars, bins=bins, density=True, alpha=0.6, label="observat")
plt.hist(simulated.flatten(), bins=bins, density=True, histtype="step", color="red", label="simulat")
plt.legend()
plt.savefig("predictiv_histograma.png")
plt.close()
