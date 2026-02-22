# Python Exercises

## What This Does

A collection of self-contained Python exercises spanning six categories: fundamental algorithms, CSV file processing, symbolic mathematics, machine learning basics, large-scale data processing, and interactive games. Each script is independently runnable and demonstrates a specific concept or technique, from computing factorials to clustering Spotify songs with K-Means.

## How It Works

**Basics** (`basics/`):
Standalone scripts implementing fundamental algorithms -- factorial computation (iterative/recursive), odd/even detection, vowel counting in strings, and finding the largest number in a collection. Each script accepts user input and prints results directly.

**CSV Exercises** (`csv_exercises/`):
Scripts that read and process CSV files using both the built-in `csv` module and `pandas`. Tasks include extracting specific columns, filtering rows by condition, computing aggregate statistics (e.g., finding the highest math score), and building DataFrames from student records in `students.csv`.

**Math** (`math/`):
Solves systems of linear equations symbolically using SymPy's `solve` and `Eq` functions. Two scripts demonstrate solving 2-variable and 3-variable systems, printing exact symbolic solutions.

**ML Basics** (`ml_basics/`):
Three machine learning exercises on real datasets:
- *Linear Regression* (`Linear_regression1.py`): Fits a scikit-learn `LinearRegression` model on `sales.csv` data and reports coefficients and predictions.
- *PCA* (`PCA_1.py`): Applies Principal Component Analysis to the Wisconsin Breast Cancer dataset (`wdbc.data`). Compares classification accuracy across four configurations: no PCA, PCA retaining 80% variance, PCA retaining 90% variance, and PCA with exactly 2 components.
- *K-Means Clustering* (`spotify_song.py`): Clusters the Spotify Top 2000 songs by audio features (tempo, energy, danceability, etc.) using scikit-learn `KMeans`. Reports the dominant genre per cluster and measures overall genre prediction accuracy.

**Data Processing** (`data_processing/`):
The billion-rows challenge: generates a large synthetic dataset and computes min, max, and average values efficiently, demonstrating techniques for processing data that approaches or exceeds available memory.

**Games** (`games/`):
An interactive terminal-based tic-tac-toe game. Two players alternate placing X and O on a 3x3 grid, with win detection and draw handling.

## Sample Output

Factorial:

```
Enter a number: 5
120
```

PCA comparison:

```
Accuracy without PCA: 0.9649
Accuracy with PCA (80% variance): 0.9561
Accuracy with PCA (90% variance): 0.9649
Accuracy with PCA (2 components): 0.9561
```

K-Means clustering on Spotify data:

```
Top Genre for Each Cluster:
Cluster 0: adult standards
Cluster 1: album rock
Cluster 2: dance pop
...
Overall Accuracy: 0.42
```

Highest math score from CSV:

```
Highest math score: 95
```

## Quick Start

```bash
# Install dependencies
./setup.sh

# Run a basics exercise
python basics/Factorial.py

# Run PCA on the breast cancer dataset
python ml_basics/PCA_1.py

# Run K-Means clustering on Spotify data
python ml_basics/spotify_song.py

# Solve a system of equations
python math/System_of_Equations.py

# Play tic-tac-toe
python games/tic-tac-toe.py
```

## Configuration

No global configuration file is required. Each script is self-contained with parameters defined inline:

| Script                    | Adjustable Parameters                                       |
|---------------------------|-------------------------------------------------------------|
| `Linear_regression1.py`   | Input CSV path, feature/target column names                 |
| `PCA_1.py`                | Variance thresholds (0.80, 0.90), number of components      |
| `spotify_song.py`         | Number of clusters (`n_clusters`), audio feature selection   |
| `billion-rows-challenge.py`| Row count, chunk size for processing                       |

## Project Structure

```
python-exercises/
├── basics/                          # Factorial, OddorEven, Vowels, etc.
├── csv_exercises/                   # CSV reading, max values, pandas operations
│   ├── read_csv_basic.py, csv2.py, csv3.py
│   ├── Student_csv.py, Student_info_through_csv.py
│   └── students.csv
├── math/                            # Systems of equations (SymPy)
│   ├── System_of_Equations.py
│   └── System_Of_Equations2.py
├── data_processing/                 # Billion-rows challenge
│   ├── billion-rows-challenge.py
│   └── min-max-avg.py
├── ml_basics/                       # Linear regression, PCA, K-Means
│   ├── Linear_regression1.py        # sklearn linear regression on sales data
│   ├── PCA_1.py                     # PCA on breast cancer dataset
│   ├── pca_data/wdbc.data          # Wisconsin Breast Cancer data
│   ├── spotify_song.py             # K-Means clustering on Spotify data
│   ├── Spotify-2000.csv
│   └── sales.csv
├── games/
│   └── tic-tac-toe.py              # Interactive terminal tic-tac-toe
├── requirements.txt                 # Python dependencies
└── setup.sh                         # Environment setup script
```

## Dependencies

- numpy
- pandas
- scikit-learn
- matplotlib
- sympy
