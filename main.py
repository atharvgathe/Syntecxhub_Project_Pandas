import pandas as pd

# Read CSV file into DataFrame
df = pd.read_csv("sample.csv")

# Display complete dataset
print("Complete Data:")
print(df)

# Display first 5 rows
print("\nFirst 5 Rows:")
print(df.head())

# Display last 5 rows
print("\nLast 5 Rows:")
print(df.tail())

# Display data types of columns
print("\nData Types:")
print(df.dtypes)

# Display column names
print("\nColumn Names:")
print(df.columns)

# Display shape of dataset
print("\nShape of Dataset:")
print(df.shape)

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Mean of Marks column
print("\nMean Marks:")
print(df["Marks"].mean())

# Median of Marks column
print("\nMedian Marks:")
print(df["Marks"].median())

# Maximum marks
print("\nMaximum Marks:")
print(df["Marks"].max())

# Minimum marks
print("\nMinimum Marks:")
print(df["Marks"].min())

# Count total students
print("\nTotal Students:")
print(df["Marks"].count())

# Filter rows where Marks > 80
filtered_df = df[df["Marks"] > 80]

print("\nStudents with Marks Greater Than 80:")
print(filtered_df)

# Select specific columns
print("\nSelected Columns (Name and Marks):")
print(df[["Name", "Marks"]])

# Slice first 3 rows
print("\nFirst 3 Rows Using Slicing:")
print(df[0:3])

# Slice rows and columns using iloc
print("\nSliced Data using iloc:")
print(df.iloc[0:3, 0:2])

# Save filtered data to CSV file
filtered_df.to_csv("filtered_students.csv", index=False)

# Save filtered data to Excel file
filtered_df.to_excel("filtered_students.xlsx", index=False)

print("\nFiltered data saved successfully!")