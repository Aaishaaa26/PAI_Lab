import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import time

from sklearn.datasets import load_digits
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

digits = load_digits()

X = digits.data
y = digits.target

print("Number of Samples:", X.shape[0])
print("Number of Features:", X.shape[1])

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

pca_2 = PCA(n_components=2)
X_2d = pca_2.fit_transform(X_scaled)

plt.figure(figsize=(8, 6))
plt.scatter(X_2d[:, 0], X_2d[:, 1], c=y, cmap='tab10', s=15)
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("Digits Dataset using PCA (2 Components)")
plt.colorbar(label="Digit")
plt.show()

pca_95 = PCA(n_components=0.95)
X_95 = pca_95.fit_transform(X_scaled)

print("Components required for 95% variance:", pca_95.n_components_)
print("Variance retained:", sum(pca_95.explained_variance_ratio_))

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.20, random_state=42, stratify=y
)

X_95_train, X_95_test, y_train, y_test = train_test_split(
    X_95, y, test_size=0.20, random_state=42, stratify=y
)

knn_original = KNeighborsClassifier(n_neighbors=5)

start = time.time()
knn_original.fit(X_train, y_train)
train_time_original = time.time() - start

start = time.time()
pred_original = knn_original.predict(X_test)
predict_time_original = time.time() - start

acc_original = accuracy_score(y_test, pred_original)

knn_pca = KNeighborsClassifier(n_neighbors=5)

start = time.time()
knn_pca.fit(X_95_train, y_train)
train_time_pca = time.time() - start

start = time.time()
pred_pca = knn_pca.predict(X_95_test)
predict_time_pca = time.time() - start

acc_pca = accuracy_score(y_test, pred_pca)

results = pd.DataFrame({
    "Model": ["Original 64 Features", "PCA 95% Variance"],
    "Accuracy": [acc_original, acc_pca],
    "Training Time": [train_time_original, train_time_pca],
    "Prediction Time": [predict_time_original, predict_time_pca]
})

print("\nModel Comparison:")
print(results.to_string(index=False))