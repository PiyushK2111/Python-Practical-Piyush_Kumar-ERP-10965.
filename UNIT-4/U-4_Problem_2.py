# Piyush_Kumar_10965_Unit:4_4.2

import numpy as np

# 1. Create 120 random values
data = np.random.randint(10, 101, 120)

# 2. Reshape into 30 days and 4 stores
matrix = data.reshape(30, 4)
print("30-Day Matrix:")
print(matrix)

# 3. Weekly view (3 weeks, 10 days, 4 stores)
weekly = matrix.reshape(3, 10, 4)
print("\nWeekly Matrix:")
print(weekly)

# 4. Row-wise statistics
print("\nRow-wise Sum:")
print(np.sum(matrix, axis=1))
print("\nRow-wise Mean:")
print(np.mean(matrix, axis=1))
print("\nRow-wise Standard Deviation:")
print(np.std(matrix, axis=1))

# 5. Column-wise statistics
print("\nColumn-wise Sum:")
print(np.sum(matrix, axis=0))
print("\nColumn-wise Mean:")
print(np.mean(matrix, axis=0))
print("\nColumn-wise Standard Deviation:")
print(np.std(matrix, axis=0))
print("\nMaximum value index of each store:")
print(np.argmax(matrix, axis=0))

# 6. Extract specific week and store
print("\nFirst Week:")
print(weekly[0])
print("\nFirst 5 days of Store 2:")
print(matrix[:5, 1])
print("\nSecond Week, Third Store:")
print(weekly[1, :, 2])

# 7. Detect outliers above 90th percentile
percentile = np.percentile(matrix, 90)
outliers = matrix[matrix > percentile]
print("\n90th Percentile:", percentile)
print("Outliers:", outliers)

# 8. Broadcasting - Percentage share
row_sum = np.sum(matrix, axis=1, keepdims=True)
percentage = (matrix / row_sum) * 100
print("\nPercentage Share:")
print(np.round(percentage, 2))

# 9. Broadcasting - Apply 5% tax
taxed_matrix = matrix * 1.05
print("\nValues after 5% Tax:")
print(np.round(taxed_matrix, 2))

# 10. Introduce invalid values
matrix = matrix.astype(float)
matrix[2, 1] = np.nan
matrix[5, 2] = np.nan
matrix[10, 0] = np.nan
print("\nMatrix with Invalid Values:")
print(matrix)

# 11. Replace invalid values using masked medians
masked = np.ma.masked_invalid(matrix)

# Calculate median of each column
medians = np.ma.median(masked, axis=0).filled(np.nan)

# Find invalid positions
rows, cols = np.where(np.isnan(matrix))

# Replace invalid values
for i in range(len(rows)):
    matrix[rows[i], cols[i]] = medians[cols[i]]
print("\nMatrix after Replacing Invalid Values:")
print(matrix)
print("\nAnalysis Completed!")
