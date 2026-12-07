# Customer Sales Data Cleaning and Preparation

## Project Overview
This project focuses on cleaning and preparing a messy customer sales dataset using Python and Pandas.

## Tools and Technologies
- Python
- Pandas
- Jupyter/Python environment

## Dataset
The dataset contains customer information, including customer IDs, names, gender, age, location, purchase details, feedback scores, email addresses, and phone numbers.

## Data Cleaning Steps
- Identified and removed duplicate records.
- Handled missing values.
- Standardized gender, city, and country values.
- Converted date columns into datetime format.
- Cleaned and converted numerical columns.
- Preserved phone numbers as strings.
- Checked the final dataset for duplicates and missing values.

## Final Output
The cleaned dataset contains **10,014 rows and 12 columns**.

Some missing Customer IDs and Last Purchase Dates were retained because reliable replacement values were unavailable.

## Project Files
- `dataset/` – Original dataset
- `data_cleaning.py` – Python data-cleaning script
- `cleaned_customer_sales_data.csv` – Cleaned dataset

## How to Run
Install Pandas:

```bash
pip install pandas
```

Run the script:

```bash
python data_cleaning.py
```

