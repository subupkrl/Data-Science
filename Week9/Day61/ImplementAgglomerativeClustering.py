import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.cluster import AgglomerativeClustering
from sklearn.preprocessing import StandardScaler, normalize
from sklearn.metrics import silhouette_score
import scipy.cluster.hierarchy as shc

# Load dataset
data = pd.read_csv('CC-GENERAL.csv')

# Remove ID column
data.drop('CUST_ID', axis=1, inplace=True)

# Handle missing values
data = data.ffill()

print(data.head())

# Define X
X = data

# Standardization
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Normalization
X_normalized = normalize(X_scaled)
X_normalized = pd.DataFrame(X_normalized)

# PCA
pca = PCA(n_components=2)
X_principal = pca.fit_transform(X_normalized)
X_principal = pd.DataFrame(X_principal, columns=['P1', 'P2'])

# Dendrogram
plt.figure(figsize=(8,8))
plt.title('Dendrogram')
shc.dendrogram(shc.linkage(X_principal, method='ward'))
plt.show()

# Agglomerative clustering visualization
for k in range(2,7):
    model = AgglomerativeClustering(n_clusters=k)
    labels = model.fit_predict(X_principal)

    plt.figure(figsize=(6,6))
    plt.scatter(X_principal['P1'], X_principal['P2'], c=labels, cmap='rainbow')
    plt.title(f'Agglomerative Clustering (k={k})')
    plt.xlabel('P1')
    plt.ylabel('P2')
    plt.show()

# Silhouette Score
k = [2,3,4,5,6]
silhouette_scores = []

for i in k:
    model = AgglomerativeClustering(n_clusters=i)
    labels = model.fit_predict(X_principal)
    score = silhouette_score(X_principal, labels)
    silhouette_scores.append(score)

plt.bar(k, silhouette_scores)
plt.xlabel('Number of clusters')
plt.ylabel('Silhouette Score')
plt.title('Silhouette Analysis')
plt.show()