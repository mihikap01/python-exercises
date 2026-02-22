import pandas as pd
from pathlib import Path
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

BASE_DIR = Path(__file__).resolve().parent

# Load the data
data = pd.read_csv(str(BASE_DIR / "Spotify-2000.csv"))

# Filter out genres with fewer than 50 examples
genre_counts = data['Top Genre'].value_counts()
data_filtered = data[data['Top Genre'].isin(genre_counts[genre_counts >= 50].index)]

# Find the number of unique genres after filtering
num_genres = data_filtered['Top Genre'].nunique()

# K-Means Clustering
numeric_data = data_filtered.select_dtypes(include='number')
scaler = StandardScaler()
scaled_data = scaler.fit_transform(numeric_data)
kmeans = KMeans(n_clusters=num_genres, random_state=42)
data_filtered['Cluster'] = kmeans.fit_predict(scaled_data)

# Identify the top genre for each cluster
top_genres = data_filtered.groupby('Cluster')['Top Genre'].apply(lambda x: x.value_counts().index[0])
def is_genre_match(row):
    return row['Top Genre'] == top_genres[row['Cluster']]
data_filtered['GenreMatch'] = data_filtered.apply(is_genre_match, axis=1)
accuracy = data_filtered['GenreMatch'].mean()

# Print the top genre for each cluster and accuracy
print("Top Genre for Each Cluster:", top_genres)
print(f"Overall Accuracy: {accuracy:.2f}")
'''
# Supervised Learning Model
X_train, X_test, y_train, y_test = train_test_split(
    scaled_data, data_filtered['Top Genre'], test_size=0.3, random_state=42)
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)

# Calculate accuracy for each genre
accuracies = {}
for genre in data_filtered['Top Genre'].unique():
    genre_mask = y_test == genre
    accuracies[genre] = accuracy_score(y_test[genre_mask], predictions[genre_mask])
print("Accuracy for each genre:", accuracies)

# Confusion Matrix
conf_matrix = confusion_matrix(y_test, predictions, labels=data_filtered['Top Genre'].unique())
print("Confusion Matrix:\n", conf_matrix)
'''