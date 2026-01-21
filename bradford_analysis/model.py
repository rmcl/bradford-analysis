import numpy as np

class BradfordModel:
    def __init__(self):
        self.points = []  # (absorbance, concentration)
        self.curve = None
        self.r2 = None

    def add_standard(self, absorbance, concentration):
        self.points.append((float(absorbance), float(concentration)))

    def fit(self):
        if len(self.points) < 3:
            raise ValueError("Need at least 3 standards for quadratic fit")

        x = np.array([a for a, _ in self.points])   # absorbance
        y = np.array([c for _, c in self.points])   # concentration

        self.curve = np.poly1d(np.polyfit(x, y, 2))

        y_pred = self.curve(x)
        ss_res = np.sum((y - y_pred) ** 2)
        ss_tot = np.sum((y - np.mean(y)) ** 2)
        self.r2 = 1 - ss_res / ss_tot

    def estimate_concentration(self, absorbance):
        if self.curve is None:
            raise RuntimeError("Model not fit")
        return float(self.curve(absorbance))
