import pandas as pd
import numpy as np

s = pd.Series([1.0, np.nan, 3.0, np.nan, 5.0])
print("original:")
print(s)
print("\nafter dropna (new series):")
print(s.dropna())
print("\noriginal still has NaNs:")
print(s)
