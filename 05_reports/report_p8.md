# Practical 8: Python Cleaning, Type Conversion and Feature Engineering

Student Name:Lahrika Pogul
Student ID:2026CS009

# Report Questions
1. What cleaning decision could affect business conclusions?

Answer: Filling missing numeric values with the median and replacing missing categorical values with "Unknown" can affect business conclusions because these choices influence calculations, summaries, and trends in the data.

2. Which engineered feature is most useful and why?

Answer: The Profit Margin feature is the most useful because it measures profitability relative to sales, making it easier to compare the performance of different products or categories.

# Procedure (Short)
Loaded the CSV dataset using Pandas.
Checked and removed duplicates.
Converted the Order Date column to datetime.
Extracted Month and Year.
Filled missing values.
Created Sales Category and Month Name features.
Exported the cleaned dataset as dataforge_cleaned.csv.


# Observation (Short)
The dataset was cleaned successfully.
Missing values and duplicates were handled.
Date columns were converted correctly.
New features were created for better analysis.
The cleaned dataset was exported successfully.


# Conclusion (Short)

The dataset was cleaned, transformed, and enhanced with new features, making it ready for accurate analysis and future use through a reusable cleaning script.