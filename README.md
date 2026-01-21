# Bradford Analysis

Simple utilities for analyzing Bradford assay plate-reader data with explicit handling of plate geometry, blanks, standards, and quadratic standard curves.

## Quick start

Duplicate this colab notebook and upload your Excel file!

https://colab.research.google.com/drive/1lQijSVx6SkmNUq7NUnjCXzVIORK-YXHZ?usp=sharing



## Basic Example

```python
from bradford_analysis.plate import PlateReader
from bradford_analysis.analysis import BradfordAnalysis
from bradford_analysis.plotting import BradfordPlotter
```

### 1. Load the plate

```python
plate = PlateReader.from_excel(
    "/content/Book1.xlsx",
    origin="C40"   # Excel cell corresponding to well A1
)

plate.preview()   # sanity check alignment
```

### 2. Define blanks, standards, and samples

```python
analysis = BradfordAnalysis(plate)

# blanks (optional)
analysis.define_blank("H11")
analysis.define_blank("H12")

# standards: well → concentration (µg/mL)
analysis.define_standard("A1", 2000)
analysis.define_standard("A2", 1500)
analysis.define_standard("A3", 1000)
analysis.define_standard("A4", 500)

# samples: name → well, MW in kDa
analysis.define_sample("RM10-A", "C7", mw_kda=10)
analysis.define_sample("RM10-B", "D8", mw_kda=50)
```

### 3. Fit the standard curve

```python
analysis.fit()
The model fits concentration as a function of absorbance (quadratic), avoiding ambiguous inversion.
```

### 4. Inspect results

```python
results = analysis.sample_results()

for name, r in results.items():
    print(
        name,
        r["absorbance"],
        r["ug_ml"],
        r["uM"],
        r["mw_kda"],
    )
```

### 5. Plot (optional)

```python
Copy code
BradfordPlotter.plot(
    analysis,
    title="Bradford Standard Curve"
)
```
