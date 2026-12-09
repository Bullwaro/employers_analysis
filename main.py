#1 - Reading dataset
import pandas as pd

PATH = 'data/data.csv'

data = pd.read_csv(PATH, sep=',')

#2 - First 20 records
print(data.head(20))

#3 - General dataset info
data.info()

#4 - Empty values
print('\nEmpty values count by column:')
print(data.isna().sum())

#5 - Fill missing values with medians in total_income
income_median = data['total_income'].median()
data['total_income'].fillna(value=income_median, inplace=True)