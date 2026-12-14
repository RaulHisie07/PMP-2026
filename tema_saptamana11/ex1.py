import numpy as np
import matplotlib.pyplot as plt
import pymc as pm
import arviz as az

visitors = np.array([100, 120, 150, 90, 200, 110, 130])
purchases = np.array([10, 15, 20, 5, 25, 12, 18])
days = len(visitors)

with pm.Model() as conversion_model:
    p = pm.Beta("p", alpha=2, beta=2, shape=days)
    k = pm.Binomial("k", n=visitors, p=p, observed=purchases)
    p_mean = pm.Deterministic("p_mean", pm.math.sum(p) / days)
    p_weighted = pm.Deterministic("p_weighted", pm.math.sum(visitors * p) / visitors.sum())
    trace = pm.sample(5000, tune=2000, chains=4, cores=1, random_seed=42)

p_samples = trace.posterior["p"].values.reshape(-1, days)
p_mean_samples = trace.posterior["p_mean"].values.flatten()
p_weighted_samples = trace.posterior["p_weighted"].values.flatten()


def show_results(name, samples):
    interval = az.hdi(samples, 0.95)
    print(name, "media =", round(samples.mean(), 4), "HDI 95% =", np.round(interval, 4))


def draw_histogram(position, title, samples):
    interval = az.hdi(samples, 0.95)
    plt.subplot(3, 3, position)
    plt.hist(samples, bins=50, density=True)
    plt.axvline(samples.mean(), color="black", label="media")
    plt.axvline(interval[0], color="red", linestyle="--", label="HDI 95%")
    plt.axvline(interval[1], color="red", linestyle="--")
    plt.title(title)


for day in range(days):
    show_results("p" + str(day + 1), p_samples[:, day])
show_results("p_mean", p_mean_samples)

plt.figure(figsize=(14, 10))
for day in range(days):
    draw_histogram(day + 1, "p" + str(day + 1), p_samples[:, day])
draw_histogram(8, "p_mean", p_mean_samples)
plt.legend()
plt.tight_layout()
plt.savefig("posterior_p.png")
plt.close()

observed_rates = purchases / visitors
posterior_means = p_samples.mean(axis=0)
for day in range(days):
    print("ziua", day + 1, "frecventa =", round(observed_rates[day], 4), "media a posteriori =", round(posterior_means[day], 4))

lowest_day = p_samples.argmin(axis=1)
prob_day4_lowest = np.mean(lowest_day == 3)
print("P(ziua 4 are rata minima) =", round(prob_day4_lowest, 4))

show_results("p_weighted", p_weighted_samples)

plt.figure(figsize=(8, 5))
plt.hist(p_mean_samples, bins=50, density=True, alpha=0.5, label="p_mean")
plt.hist(p_weighted_samples, bins=50, density=True, alpha=0.5, label="p_weighted")
plt.legend()
plt.savefig("mean_vs_weighted.png")
plt.close()

new_visitors = 150
with conversion_model:
    new_purchases = pm.Binomial("new_purchases", n=new_visitors, p=p[6])
    predictions = pm.sample_posterior_predictive(trace, var_names=["new_purchases"], random_seed=42)

new_purchases_samples = predictions.posterior_predictive["new_purchases"].values.flatten()
prob_at_least_20 = np.mean(new_purchases_samples >= 20)
print("media achizitii noi =", round(new_purchases_samples.mean(), 2))
print("P(cel putin 20 achizitii) =", round(prob_at_least_20, 4))

plt.figure(figsize=(8, 5))
values = np.arange(new_purchases_samples.min(), new_purchases_samples.max() + 2) - 0.5
plt.hist(new_purchases_samples, bins=values, density=True, edgecolor="white")
plt.axvline(19.5, color="red", linestyle="--", label="pragul de 20")
plt.xlabel("numar de achizitii")
plt.ylabel("probabilitate")
plt.legend()
plt.savefig("predictive.png")
plt.close()
