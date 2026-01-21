import numpy as np
from .model import BradfordModel

class BradfordAnalysis:
    def __init__(self, plate):
        self.plate = plate
        self.model = BradfordModel()
        self.blanks = []
        self.samples = {}
        self.standards = {}

    def define_blank(self, well):
        self.blanks.append(well)

    def blank_value(self):
        if not self.blanks:
            return 0.0
        return np.mean([self.plate.get(w) for w in self.blanks])

    def define_standard(self, well, concentration):
        self.standards[well] = float(concentration)

    def define_sample(self, name, well, mw_kda=None):
        self.samples[name] = {"well": well, "mw": mw_kda}

    def fit(self):
        blank = self.blank_value()
        for well, conc in self.standards.items():
            abs_val = self.plate.get(well) - blank
            self.model.add_standard(abs_val, conc)
        self.model.fit()

    def sample_results(self):
        blank = self.blank_value()
        results = {}

        for name, info in self.samples.items():
            abs_val = self.plate.get(info["well"]) - blank
            conc = self.model.estimate_concentration(abs_val)
            uM = conc / info["mw"] if info["mw"] else None

            results[name] = {
                "absorbance": abs_val,
                "ug_ml": conc,
                "uM": uM,
                "mw_kda": info["mw"],
            }

        return results
