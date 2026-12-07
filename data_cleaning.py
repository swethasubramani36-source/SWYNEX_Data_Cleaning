import pandas as pd
df=pd.read_csv("dataset/messy_customer_sales_data.csv")
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print("\nMissing values in each column:")
print(df.isnull().sum())
print("\nDuplicate rows:")
print(df.duplicated().sum())
print("\nDataset shape after removing duplicates:")
print(df.shape)

print("\nDuplicate rows after cleaning:")
print(df.duplicated().sum())
print("\nCurrent data types:")
print(df.dtypes)
print("\nAge values:")
print(df["Age"].value_counts(dropna=False).head(20))
age_numeric = pd.to_numeric(df["Age"], errors="coerce")

invalid_ages = df.loc[
    df["Age"].notna() & age_numeric.isna(), "Age"
]

print("\nInvalid Age values:")
print(invalid_ages.unique())

df["Age"] = df["Age"].str.replace(
    r"\s*years?$", "", regex=True
)

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

print("\nAge column after cleaning:")
print(df["Age"].head(20))

print("\nAge data type:")
print(df["Age"].dtype)

print("\nMissing Age values:")
print(df["Age"].isnull().sum())
# Filling missing Age values with median
age_median = df["Age"].median()

df["Age"] = df["Age"].fillna(age_median)

print("\nMedian Age:", age_median)

print("\nMissing Age values after filling:")
print(df["Age"].isnull().sum())
print("\nGender values before cleaning:")
print(df["Gender"].value_counts(dropna=False))
df["Gender"] = df["Gender"].str.strip().str.lower()

df["Gender"] = df["Gender"].replace({
    "f": "Female",
    "female": "Female",
    "m": "Male",
    "male": "Male"
})

print("\nGender values after cleaning:")
print(df["Gender"].value_counts(dropna=False))
print("\nCity values before cleaning:")
print(df["City"].value_counts(dropna=False)) 
df["City"] = df["City"].str.strip().str.title()

print("\nCity values after cleaning:")
print(df["City"].value_counts(dropna=False))
print("\nCountry values before cleaning:")
print(df["Country"].value_counts(dropna=False))
df["Country"] = df["Country"].str.strip().str.lower()

df["Country"] = df["Country"].replace({
    "ind": "India",
    "india": "India"
})

print("\nCountry values after cleaning:")
print(df["Country"].value_counts(dropna=False))
print("\nSignup Date values before cleaning:")
print(df["Signup_Date"].head(10))
df["Signup_Date"] = pd.to_datetime(
    df["Signup_Date"], errors="coerce"
)

print("\nSignup Date after cleaning:")
print(df["Signup_Date"].head(10))

print("\nSignup Date data type:")
print(df["Signup_Date"].dtype)
print("\nLast Purchase Date before cleaning:")
print(df["Last_Purchase_Date"].head(10))

print("\nData type:")
print(df["Last_Purchase_Date"].dtype)
df["Last_Purchase_Date"] = pd.to_datetime(
    df["Last_Purchase_Date"], errors="coerce"
)

print("\nLast Purchase Date after cleaning:")
print(df["Last_Purchase_Date"].head(10))

print("\nData type:")
print(df["Last_Purchase_Date"].dtype)
print("\nPurchase Amount before cleaning:")
print(df["Purchase_Amount"].head(10))

print("\nData type:")
print(df["Purchase_Amount"].dtype)
print("\nMissing Purchase Amounts:")
print(df["Purchase_Amount"].isnull().sum())
purchase_median = df["Purchase_Amount"].median()

print("Median Purchase Amount:", purchase_median)
df["Purchase_Amount"] = df["Purchase_Amount"].fillna(purchase_median)

print("\nMissing values after cleaning:")
print(df["Purchase_Amount"].isnull().sum())
print("\nFeedback Score before cleaning:")
print(df["Feedback_Score"].head(10))

print("\nData type:")
print(df["Feedback_Score"].dtype)
print("\nFeedback Score value counts:")
print(df["Feedback_Score"].value_counts(dropna=False).sort_index())
feedback_median = df["Feedback_Score"].median()

print("Median Feedback Score:", feedback_median)
df["Feedback_Score"] = df["Feedback_Score"].fillna(feedback_median)

print("\nMissing Feedback Scores after cleaning:")
print(df["Feedback_Score"].isnull().sum())
print("\nCustomer ID before cleaning:")
print(df["Customer_ID"].head(10))

print("\nData type:")
print(df["Customer_ID"].dtype)

print("\nMissing Customer IDs:")
print(df["Customer_ID"].isnull().sum())
print("\nDuplicate Customer IDs:")
print(df["Customer_ID"].duplicated().sum())
print("\nMost repeated Customer IDs:")
print(df["Customer_ID"].value_counts().head(10))
print(df[df["Customer_ID"] == "CUST6560"])
print(
    df[df["Customer_ID"] == "CUST6560"].to_string(index=False)
)
print("\nExact duplicate rows now:")
print(df.duplicated().sum())
df = df.drop_duplicates()

print("\nDataset shape after removing duplicates:")
print(df.shape)

print("\nDuplicate rows remaining:")
print(df.duplicated().sum())
print("\nDuplicate Customer IDs:")
print(df["Customer_ID"].duplicated().sum())

print("\nMissing Customer IDs:")
print(df["Customer_ID"].isnull().sum())
print("\nDuplicate non-missing Customer IDs:")
print(df["Customer_ID"].dropna().duplicated().sum())
duplicate_ids = df["Customer_ID"].dropna().value_counts()

print("\nRepeated Customer IDs:")
print(duplicate_ids[duplicate_ids > 1])
print(
    df[df["Customer_ID"] == "CUST7652"].to_string(index=False)
)
repeated_ids = duplicate_ids[duplicate_ids > 1].index

print(
    df[df["Customer_ID"].isin(repeated_ids)]
    .sort_values("Customer_ID")
    .to_string(index=False)
)
print("\nMinimum Age:", df["Age"].min())
print("Maximum Age:", df["Age"].max())
print("\nFinal missing values in each column:")
print(df.isnull().sum())
print("\nFinal duplicate rows:")
print(df.duplicated().sum())
print("\nFinal dataset shape:")
print(df.shape)
# Filling missing categorical values

df["Gender"] = df["Gender"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")
df["Country"] = df["Country"].fillna("Unknown")

print("\nMissing values after filling categorical columns:")
print(df[["Gender", "City", "Country"]].isnull().sum())
print("\nMissing Last Purchase Dates:")
print(df["Last_Purchase_Date"].isnull().sum())

print("\nLast Purchase Date data type:")
print(df["Last_Purchase_Date"].dtype)
print("\nRemaining missing values:")
print(df.isnull().sum())
print("\nRemaining missing values:")
print(df.isnull().sum())
# Saving the cleaned dataset

df.to_csv("cleaned_customer_sales_data.csv", index=False)

print("\nCleaned dataset saved successfully!")
# Verifying the cleaned dataset

cleaned_df = pd.read_csv("cleaned_customer_sales_data.csv")

print("\nCleaned file shape:")
print(cleaned_df.shape)

print("\nDuplicate rows in saved file:")
print(cleaned_df.duplicated().sum())

print("\nMissing values in saved file:")
print(cleaned_df.isnull().sum())


print("\nPhone numbers before cleaning:")
print(df["Phone_Number"].head(10))

print("\nPhone number data type:")
print(df["Phone_Number"].dtype)
# Converting phone numbers into text format

df["Phone_Number"] = df["Phone_Number"].astype("string")

print("\nPhone Number data type after cleaning:")
print(df["Phone_Number"].dtype)
df.to_csv("cleaned_customer_sales_data.csv", index=False)
print("\nFinal data types:")
print(df.dtypes)

print("\nFinal dataset shape:")
print(df.shape)

print("\nFinal duplicate count:")
print(df.duplicated().sum())
# Final saved file verification

final_df = pd.read_csv(
    "cleaned_customer_sales_data.csv",
    dtype={"Phone_Number": "string"}
)

print("\nFinal saved CSV shape:")
print(final_df.shape)

print("\nPhone Number type in saved CSV:")
print(final_df["Phone_Number"].dtype)

print("\nDuplicate rows in saved CSV:")
print(final_df.duplicated().sum())