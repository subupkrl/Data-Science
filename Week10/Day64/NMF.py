import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Creating data with missing values
np.random.seed(0)
data = np.random.rand(10, 5)
data[2, 1] = np.nan
data[5, 3] = np.nan
data[7, 2] = np.nan

df = pd.DataFrame(data, columns=[f'Feature_{i}' for i in range(data.shape[1])])

print(df)


zero_imputed = df.fillna(0)
print(zero_imputed)


mean_imputed = df.fillna(df.mean())
print(mean_imputed)


from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer

imputer = IterativeImputer(max_iter=10, random_state=0)
df_imputed = imputer.fit_transform(df)
df_imputed = pd.DataFrame(df_imputed, columns=df.columns)

print("Data after Iterative Imputation:")
print(df_imputed)


from sklearn.decomposition import NMF

model = NMF(n_components=2, init='random', random_state=0)
W = model.fit_transform(df_imputed)  
H = model.components_

data_reconstructed = np.dot(W, H)
print("Reconstructed Data from NMF:")
print(pd.DataFrame(data_reconstructed, columns=df.columns))


from sklearn.impute import KNNImputer

imputer = KNNImputer(n_neighbors=3)
df_imputed = imputer.fit_transform(df)
print("Data after KNN imputation:")
print(pd.DataFrame(df_imputed, columns=df.columns))


model = NMF(n_components=2, init='random', random_state=0)
W = model.fit_transform(df_imputed)
H = model.components_

data_reconstructed = np.dot(W, H)

print("\nNMF W Matrix (Features):")
print(W)
print("\nNMF H Matrix (Components):")
print(H)
print("\nReconstructed Data from NMF:")
print(pd.DataFrame(data_reconstructed, columns=df.columns))


from sklearn.metrics import mean_squared_error

def compute_rmse(original, reconstructed):
    original_df = pd.DataFrame(original, columns=df.columns)
    reconstructed_df = pd.DataFrame(reconstructed, columns=df.columns)
    original_df.fillna(0, inplace=True) 
    return np.sqrt(mean_squared_error(original_df, reconstructed_df))

rmse = compute_rmse(df, data_reconstructed)
print(f'RMSE: {rmse}')