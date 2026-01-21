from bradford_analysis import model
import numpy as np
import matplotlib.pyplot as plt

class BradfordPlotter:
    @staticmethod
    def plot(analysis, figsize=(8,6), title=None, show_legend=True):
        model = analysis.model
        blank = analysis.blank_value()

        conc = np.array(list(analysis.standards.values()))
        abs_ = np.array([analysis.plate.get(w) - blank for w in analysis.standards.keys()])

        plt.figure(figsize=figsize)
        plt.scatter(abs_, conc, label="Standards", color="black")

        xs = np.linspace(min(abs_), max(abs_), 400)
        ys = model.curve(xs)

        a, b, c = model.curve.c
        plt.plot(
            xs,
            ys,
            label=f"y={a:.1f}x²{b:+.1f}x{c:+.1f}, R²={model.r2:.3f}",
        )

        for name, r in analysis.sample_results().items():
            plt.scatter(r["absorbance"], r["ug_ml"], marker="D", label=name)

        plt.xlabel("Absorbance (blank subtracted)")
        plt.ylabel("Concentration (µg/mL)")
        if show_legend:
            plt.legend()

        if not title:
            title = "Bradford Assay Standard Curve"
        plt.title(title)

        plt.tight_layout()
        plt.show()
