import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import re

class PlateReader:
    def __init__(self, plate_array):
        self._plate = plate_array

    @classmethod
    def from_excel(cls, path, origin):
        df = pd.read_excel(path, header=None)
        start_row, start_col = cls._excel_to_index(origin)

        plate = np.zeros((8, 12), dtype=float)

        for i in range(8):
            for j in range(12):
                v = df.iloc[start_row + i, start_col + j]
                try:
                    plate[i, j] = float(v)
                except Exception:
                    raise ValueError(
                        f"Non-numeric plate value at Excel row {start_row+i+1}, col {start_col+j+1}: {v}"
                    )
        return cls(plate)

    @staticmethod
    def _excel_to_index(cell):
        m = re.match(r"([A-Z]+)(\d+)", cell.upper())
        if not m:
            raise ValueError(f"Invalid Excel cell: {cell}")
        col_letters, row_num = m.groups()
        col = 0
        for c in col_letters:
            col = col * 26 + (ord(c) - ord('A') + 1)
        return int(row_num) - 1, col - 1

    def get(self, well):
        row = ord(well[0].upper()) - ord('A')
        col = int(well[1:]) - 1
        return self._plate[row, col]

    def as_array(self):
        return self._plate.copy()

    def preview(self, cmap="viridis"):
        fig, ax = plt.subplots(figsize=(12, 4))
        im = ax.imshow(self._plate, cmap=cmap, aspect="auto")
        ax.set_xticks(range(12))
        ax.set_xticklabels(range(1, 13))
        ax.set_yticks(range(8))
        ax.set_yticklabels(list("ABCDEFGH"))
        for i in range(8):
            for j in range(12):
                ax.text(j, i, f"{self._plate[i,j]:.2f}", ha="center", va="center", fontsize=8)
        fig.colorbar(im, ax=ax, label="Absorbance")
        ax.set_title("Parsed Plate Preview (Raw Absorbance)")
        plt.tight_layout()
        plt.show()
