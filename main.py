#1 - Reading dataset
import pandas as pd

PATH = 'data/data.csv'

data = pd.read_csv(PATH, sep=',')

#2 - First 20 records
print(data.head(20))

#3 - General dataset info
data.info()