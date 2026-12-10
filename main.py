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
print(data.isna().sum(), end='\n\n')

#5 - Fill missing values in total_income with the median
income_median = data['total_income'].median()
data['total_income'] = data['total_income'].fillna(value=income_median)

#6 - Handle negative values in days_employed
data['days_employed'] = data['days_employed'].abs()

#7 - Median income by income type
print('Total income medians by type of activity:')
print(data.groupby('income_type')['total_income'].median().round())

#8 - Children unique values
print(data['children'].unique())

#9 - Fixing children anomalies
children_anomalies_mask = (data['children'] == -1) | (data['children'] == 20)
data = data.loc[~children_anomalies_mask]

#10 - Check children unique values
print(data['children'].unique())

#11 - Fill missing values in days_employed with the median by income type
days_employed_medians = data.groupby('income_type')['days_employed'].median()
data['days_employed'] = data['days_employed'].fillna(data['income_type'].map(days_employed_medians))

#12 - Check missing values
print('\nMissing values:')
print(data.isna().sum().sum(), end='\n')

#13 - Change type of total_income
data['total_income'] = data['total_income'].astype('int64')

#14 - Handle implicit duplicates in the education column
data['education'] = data['education'].str.lower()

#15 - Count and drop duplicate records
print('Duplicates count:')
duplicated_counter = data.duplicated().sum()
print(duplicated_counter, end='\n\n')
if duplicated_counter != 0:
    data = data.drop_duplicates()

#16 - Categorize total income
data.loc[data['total_income'] <= 30000, 'total_income_category'] = 'E'
data.loc[data['total_income'].between(30001, 50000), 'total_income_category'] = 'D'
data.loc[data['total_income'].between(50001, 200000), 'total_income_category'] = 'C'
data.loc[data['total_income'].between(200001, 1000000), 'total_income_category'] = 'B'
data.loc[data['total_income'] > 1000000, 'total_income_category'] = 'A'

#17 - Show unique credit purposes
print('Credit purposes:')
print(data['purpose'].unique(), end='\n\n')

#18 - Purpose categorize function
def categorize_purpose(purpose):
    if 'авто' in purpose:
        return 'операции с автомобилем'
    if 'недвиж' in purpose or 'жиль' in purpose:
        return 'операции с недвижимостью'
    if 'образ' in purpose:
        return 'получение образования'
    if 'свад' in purpose:
        return 'проведение свадьбы'

data['purpose_category'] = data['purpose'].apply(categorize_purpose)
print('Number of missing values in categories:')
print(data['purpose_category'].isna().sum())