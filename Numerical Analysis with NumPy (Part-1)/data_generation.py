import numpy as np
import csv

# 1. GDP Data (Simple 1D List)
# Year-over-Year GDP growth for 4 quarters
with open('gdp_growth.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow([2.1])
    writer.writerow([1.8])
    writer.writerow([2.5])
    writer.writerow([3.0])

# 2. Inflation Matrix (2D Data)
# Rows = Years, Cols = Quarters
with open('inflation_matrix.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow([1.1, 1.2, 1.5, 1.8]) # Year 1
    writer.writerow([2.0, 2.2, 2.5, 2.9]) # Year 2

# 3. Monthly Raw Data (For Reshaping)
# 12 months of raw CPI index values
with open('monthly_cpi.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    for i in range(1, 13):
        writer.writerow([i])

# 4. USD Reserves (For Currency Conversion)
# Reserves in Millions USD
with open('usd_reserves.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow([100])
    writer.writerow([200])
    writer.writerow([300])
    writer.writerow([450])

# 5. Historical Policy Rates (For Stats & Filtering)
# A mix of rates including an outlier crisis spike
with open('policy_rates.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    data = [2.1, 2.3, 2.1, 1.9, 5.0, 2.2, 1.8, 1.7, 2.0, 2.1]
    for rate in data:
        writer.writerow([rate])

print("✅ All CSV datasets generated successfully!")