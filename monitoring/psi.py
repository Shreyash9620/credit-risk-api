import numpy as np
import pandas as pd

def psi(baseline, recent, groups=10):
    edges = np.unique(np.quantile(baseline, np.linspace(0, 1, groups + 1)))
    edges[0], edges[-1] = -np.inf, np.inf
    b = np.histogram(baseline, edges)[0] / len(baseline)
    r = np.histogram(recent, edges)[0] / len(recent)
    b, r = np.clip(b, 0.0001, None), np.clip(r, 0.0001, None)
    return float(np.sum((r - b) * np.log(r / b)))

if __name__ == "__main__":
    baseline = pd.read_csv("baseline_scores.csv")["score"]
    similar = baseline.sample(1000, random_state=42)
    riskier = (similar * 2).clip(upper=1)
    print("Similar customers:", round(psi(baseline, similar), 3))
    print("Riskier customers:", round(psi(baseline, riskier), 3))
