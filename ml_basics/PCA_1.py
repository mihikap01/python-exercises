import pandas as pd
from pathlib import Path
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent

# Load the data into a DataFrame
file_path = str(BASE_DIR / "pca_data" / "wdbc.data")
column_names = ['ID', 'Diagnosis', 'Mean Radius', 'Mean Texture', 'Mean Perimeter', 'Mean Area', 'Mean Smoothness', 'Mean Compactness', 'Mean Concavity', 'Mean Concave Points', 'Mean Symmetry', 'Mean Fractal Dimension', 'SE Radius', 'SE Texture', 'SE Perimeter', 'SE Area', 'SE Smoothness', 'SE Compactness', 'SE Concavity', 'SE Concave Points', 'SE Symmetry', 'SE Fractal Dimension', 'Worst Radius', 'Worst Texture', 'Worst Perimeter', 'Worst Area', 'Worst Smoothness', 'Worst Compactness', 'Worst Concavity', 'Worst Concave Points', 'Worst Symmetry', 'Worst Fractal Dimension']
data = pd.read_csv(file_path, names=column_names, header=None)
data = data.drop(columns=['ID'])

# Encode the Diagnosis column
label_encoder = LabelEncoder()
data['Diagnosis'] = label_encoder.fit_transform(data['Diagnosis'])

# Split features and target labels
X = data.drop(columns=['Diagnosis'])
y = data['Diagnosis']

# Split the data into training and testing sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Without PCA
model_without_pca = LogisticRegression(max_iter=1000, solver='newton-cg', random_state=42)
model_without_pca.fit(X_train, y_train)
predictions_without_pca = model_without_pca.predict(X_test)
accuracy_without_pca = accuracy_score(y_test, predictions_without_pca)
print("Accuracy without PCA:", accuracy_without_pca)

# With PCA (80% variance)
pca_80 = PCA(n_components=0.8)
X_train_pca_80 = pca_80.fit_transform(X_train)
X_test_pca_80 = pca_80.transform(X_test)

model_with_pca_80 = LogisticRegression(max_iter=1000, solver='newton-cg', random_state=42)
model_with_pca_80.fit(X_train_pca_80, y_train)
predictions_with_pca_80 = model_with_pca_80.predict(X_test_pca_80)
accuracy_with_pca_80 = accuracy_score(y_test, predictions_with_pca_80)
print("Accuracy with PCA (80% variance):", accuracy_with_pca_80)

# With PCA (90% variance)
pca_90 = PCA(n_components=0.9)
X_train_pca_90 = pca_90.fit_transform(X_train)
X_test_pca_90 = pca_90.transform(X_test)

model_with_pca_90 = LogisticRegression(max_iter=1000, solver='newton-cg', random_state=42)
model_with_pca_90.fit(X_train_pca_90, y_train)
predictions_with_pca_90 = model_with_pca_90.predict(X_test_pca_90)
accuracy_with_pca_90 = accuracy_score(y_test, predictions_with_pca_90)
print("Accuracy with PCA (90% variance):", accuracy_with_pca_90)

# With PCA (90% variance)
pca_90 = PCA(n_components=2)
X_train_pca_90 = pca_90.fit_transform(X_train)
X_test_pca_90 = pca_90.transform(X_test)

model_with_pca_90 = LogisticRegression(max_iter=1000, solver='newton-cg', random_state=42)
model_with_pca_90.fit(X_train_pca_90, y_train)
predictions_with_pca_90 = model_with_pca_90.predict(X_test_pca_90)
accuracy_with_pca_90 = accuracy_score(y_test, predictions_with_pca_90)
print("Accuracy with PCA (2 components):", accuracy_with_pca_90)

# Apply PCA for visualization
pca_2d = PCA(n_components=2)
X_pca_2d = pca_2d.fit_transform(X)

# Visualize data using top 2 principal components
plt.figure(figsize=(8, 6))
plt.scatter(X_pca_2d[:, 0], X_pca_2d[:, 1], c=y, cmap='coolwarm', edgecolor='k', alpha=0.7)
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('Top 2 Principal Components')
plt.colorbar(label='Diagnosis (0: benign, 1: malignant)')
plt.show()
