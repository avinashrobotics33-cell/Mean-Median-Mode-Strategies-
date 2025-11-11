import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
dataset=pd.read_csv(r"C:\Users\Lenovo\Desktop\Pyhton_Practice\17-03-2022\Dataset.csv")
x=dataset.iloc[:, :-1].values
y=dataset.iloc[:,3].values
from sklearn.impute import SimpleImputer
imputer = SimpleImputer()
imputer = SimpleImputer(missing_values= np.nan, strategy= 'most_frequent', fill_value=None, copy=True)
imputer = imputer.fit(x[:,1:3])
x[:, 1:3] = imputer.transform(x[:,1:3])
