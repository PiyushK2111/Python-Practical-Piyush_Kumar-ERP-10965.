# Piyush_Kumar_10965_Unit:5_5.1

import pandas as pd
import numpy as np

# 1. Create DataFrame with 15+ transactions
data = {
    "Order_ID": [101,102,103,104,105,106,107,108,109,110,
                 111,112,113,114,115,115,116],
    "Date": ["2026-12-01","2026-12-02","2026-12-03",
             "2026-12-04","2026-12-05","2026-12-06",
             "2026-12-07","2026-12-08","2026-12-09",
             "2026-12-10","2026-12-11","2026-12-12",
             "2026-12-13","2026-12-14","2026-12-15",
             "2026-12-15","2026-12-16"],
    "Region": ["North","South","East","West","North",
               "South","East","West","North","South",
               "East","West","North","South","East",
               "East","West"],
    "Category": ["Electronics","Clothing","Food","Electronics",
                 "Food","Clothing","Electronics","Food",
                 "Clothing","Food","Electronics","Clothing",
                 "Food","Electronics","Clothing","Clothing","Food"],
    "Product": ["Laptop","Shirt","Rice","Mobile","Milk",
                "Jeans","Tablet","Wheat","Shoes","Oil",
                "Laptop","Shirt","Rice","Mobile","Jeans",
                "Jeans","Milk"],
    "Units_Sold": [2,5,10,3,8,4,2,6,5,7,3,4,9,2,5,5,8],
    "Unit_Price": [50000,800,60,20000,50,1200,15000,45,
                   2000,150,50000,800,60,20000,1200,1200,50]
}
df = pd.DataFrame(data)

# Introduce missing values
df.loc[2, "Units_Sold"] = np.nan
df.loc[5, "Unit_Price"] = np.nan
df.loc[8, "Region"] = np.nan

# Display original data
print("\nOriginal DataFrame:")
print(df)

# 2. Remove duplicate rows
df = df.drop_duplicates()
print("\nAfter Removing Duplicates:")
print(df)

# 3. Handle missing values

# Fill numeric columns using median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)
df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Fill categorical column using mode
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)
print("\nAfter Filling Missing Values:")
print(df)

# 4. Calculate Total Sales using Series arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price
print("\nTotal Sales:")
print(df[["Product", "Units_Sold", "Unit_Price", "Total_Sales"]])

# 5. Demonstrate Series alignment
series1 = pd.Series([100, 200, 300], index=["A", "B", "C"])
series2 = pd.Series([10, 20, 30], index=["B", "C", "D"])
print("\nSeries Alignment:")
print(series1 + series2)

# 6. Filtering using loc
print("\nNorth Region Sales:")
print(df.loc[df["Region"] == "North"])

# 7. Filtering using iloc
print("\nFirst 5 Rows:")
print(df.iloc[0:5])

# 8. GroupBy Region
print("\nRegion-wise Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# 9. GroupBy Category
print("\nCategory-wise Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# 10. Statistical description
print("\nStatistical Description:")
print(df.describe())

# 11. Final DataFrame
print("\nFinal Cleaned DataFrame:")
print(df)
