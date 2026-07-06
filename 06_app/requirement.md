# EDA Automation App Requirement

## 1. User

* Data Analyst
* Student
* Business Analyst

## 2. Problem

Performing Exploratory Data Analysis (EDA) manually for every CSV file is repetitive and time-consuming. Users need a simple application that automatically analyzes the dataset and provides useful insights.

## 3. Input CSV Format

The application accepts a CSV file containing tabular data. The dataset may include numeric, categorical, and date columns.

## 4. Expected Outputs

After uploading a CSV file, the application should display:

* Dataset shape (rows and columns)
* Column names
* Data types
* Missing-value table
* Numeric summary statistics
* Histogram
* Bar chart
* Line chart
* Top 10 records by Sales (or another meaningful numeric column)

## 5. Extra Feature

The application displays the Top 10 records based on the Sales column to help users identify high-value transactions.

## 6. Success Criteria

The application is considered successful if it:

* Accepts a CSV file without errors.
* Automatically performs EDA.
* Displays dataset information and summary statistics.
* Generates at least three charts.
* Helps users understand the dataset quickly without writing Python code.
