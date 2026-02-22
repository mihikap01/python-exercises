import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

from sklearn import datasets, linear_model
from sklearn.metrics import mean_squared_error, r2_score

BASE_DIR = Path(__file__).resolve().parent

sales = np.loadtxt(str(BASE_DIR / "sales.csv"), delimiter=",", dtype=str)

# Load the dataset
sales_X, sales_y = datasets.load_sales(return_X_y=True)

# Use only one feature
sales_X = sales_X[:, np.newaxis, 2]

# Split the data into training/testing sets
sales_X_train = sales_X[:-20]
sales_X_test = sales_X[-20:]

# Split the targets into training/testing sets
sales_y_train = sales_y[:-20]
sales_y_test = sales_y[-20:]

# Create linear regression object
regr = linear_model.LinearRegression()

# Train the model using the training sets
regr.fit(sales_X_train, sales_y_train)

# Make predictions using the testing set
sales_y_pred = regr.predict(sales_X_test)

# The coefficients
print("Coefficients: \n", regr.coef_)
# The mean squared error
print("Mean squared error: %.2f" % mean_squared_error(sales_y_test, sales_y_pred))
# The coefficient of determination: 1 is perfect prediction
print("Coefficient of determination: %.2f" % r2_score(sales_y_test, sales_y_pred))

# Plot outputs
plt.scatter(sales_X_test, sales_y_test, color="black")
plt.plot(sales_X_test, sales_y_pred, color="blue", linewidth=3)

plt.xticks(())
plt.yticks(())

plt.show()
