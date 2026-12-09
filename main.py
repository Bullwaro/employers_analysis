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

#5 - Fill missing values in total_income with the median
income_median = data['total_income'].median()
data['total_income'] = data['total_income'].fillna(value=income_median)

#6 - Handle negative values in days_employed
data['days_employed'] = data['days_employed'].abs()