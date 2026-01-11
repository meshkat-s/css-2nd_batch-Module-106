# Numerical Analysis with NumPy(Part-1)
**Format:** Google Colab

---

## 1. NumPy Introduction & Getting Started
First, we import the library. This is the industry standard step.

```python
import numpy as np

# Verify installation
print(f"NumPy Version: {np.__version__}")


## We convert standard Python lists into NumPy Arrays (Vectors) to perform analysis.

# 0-D: A single Policy Rate target
target = np.array(2.0)

# 2-D: A matrix of Inflation (Rows=Years, Cols=Quarters)
inflation_matrix = np.array([
    [1.1, 1.2, 1.5, 1.8],  # Year 1
    [2.0, 2.2, 2.5, 2.9]   # Year 2
])

print("Dimensions:", inflation_matrix.ndim)
print("Shape (Rows, Cols):", inflation_matrix.shape)


NumPy Creating Arrays

We convert standard Python lists into NumPy Arrays (Vectors) to perform analysis.

# A list of Quarterly GDP Growth (%)
gdp_list = [2.1, 1.8, 2.5, 3.0]

# Convert to NumPy Array
gdp_arr = np.array(gdp_list)

print(gdp_arr)
print(type(gdp_arr))


Dimensions & Shapes

Understanding the structure of your data.

# 0-D: A single Policy Rate target
target = np.array(2.0)

# 2-D: A matrix of Inflation (Rows=Years, Cols=Quarters)
inflation_matrix = np.array([
    [1.1, 1.2, 1.5, 1.8],  # Year 1
    [2.0, 2.2, 2.5, 2.9]   # Year 2
])

print("Dimensions:", inflation_matrix.ndim)
print("Shape (Rows, Cols):", inflation_matrix.shape)


Indexing and Slicing

Extracting specific data points (e.g., Q1 of Year 2).

# Accessing Year 2, Q3 (Index 1, Index 2)
# Remember: Python starts counting at 0
print("Y2 Q3 Inflation:", inflation_matrix[1, 2])

# Slicing: Get the first 2 quarters of Year 1
# Syntax: [row, start_col:end_col] (End is excluded)
print("Y1 H1 Inflation:", inflation_matrix[0, 0:2])

Data Types

Financial data usually requires floats (decimals).

# Checking type
print(gdp_arr.dtype)

# Converting Integer to Float
int_arr = np.array([1, 2, 3])
float_arr = int_arr.astype('f')
print(float_arr)
print(float_arr.dtype)


Copy vs View

Protecting your original dataset.

rates = np.array([5.0, 5.25, 5.5])

# View: Connected to original
x = rates.view()
x[0] = 0.0
print("Original modified by View:", rates) # Original changes!

# Copy: Independent
rates = np.array([5.0, 5.25, 5.5])
y = rates.copy()
y[0] = 99.9
print("Original safe from Copy:", rates) # Original unchanged


Reshaping

Organizing linear data into a table.


# 12 months of raw monthly data
monthly_data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

# Reshape into 4 Quarters of 3 Months
quarterly_view = monthly_data.reshape(4, 3)
print(quarterly_view)


Joining & Splitting

Merging and dividing datasets.

# Joining Q1 and Q2 data
q1 = np.array([1.1, 1.2])
q2 = np.array([1.3, 1.4])
h1 = np.concatenate((q1, q2))
print("H1 Data:", h1)

# Splitting H1 back into 2 quarters
new_quarters = np.array_split(h1, 2)
print("Split:", new_quarters)


Searching & Sorting

Finding specific values and ranking.


rates = np.array([3.5, 2.0, 4.0, 5.25, 2.0])

# Search: Where was the rate 2.0%?
x = np.where(rates == 2.0)
print("Indices where rate was 2.0:", x)

# Sort: Rank from lowest to highest
print("Sorted Rates:", np.sort(rates))

Normal Distribution (Simulation)

Simulating market conditions.

from numpy import random

# Simulate 1000 days of FX movements
# Mean = 0, Std Dev = 0.1
fx_movements = random.normal(loc=0, scale=0.1, size=1000)

print(fx_movements[:10]) # Print first 10

Simple Arithmetic & Currency Conversion

Vectorized math (The power of NumPy).


usd_reserves = np.array([100, 200, 300]) # In millions
exchange_rate = 0.92

# Convert ALL values at once (No loop needed)
eur_reserves = usd_reserves * exchange_rate
print("EUR Reserves:", eur_reserves)

Summations & Products

Aggregating data.

returns = np.array([1.02, 1.03, 0.99]) # +2%, +3%, -1%

# Total Cumulative Return (Product)
total_return = np.prod(returns)
print(f"Total Return Factor: {total_return:.4f}")

# Total Sum
print("Sum:", np.sum(returns))


Descriptive Statistics

Policy analysis metrics.

data = np.array([2.1, 2.3, 2.1, 1.9, 5.0, 2.2]) # Note the 5.0 outlier

print("Mean (Avg):", np.mean(data))
print("Median (Middle):", np.median(data)) # Less affected by 5.0
print("Std Dev (Volatility):", np.std(data))

Boolean Filtering

Extracting data based on conditions.

inflation = np.array([1.5, 1.8, 2.1, 2.5, 1.9])

# Create a filter (Mask)
high_inflation_filter = inflation > 2.0

# Apply filter
breach_months = inflation[high_inflation_filter]

print("Months above 2% target:", breach_months)

LCM & GCD (Utilities)

Finding common cycles.

# Reporting cycles: 4 weeks vs 6 weeks
# When do they overlap?
print("Next overlap (LCM):", np.lcm(4, 6))