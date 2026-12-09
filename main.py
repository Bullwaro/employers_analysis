import pandas as pd

PATH = 'data/data.csv'

df = pd.read_csv(PATH, sep=',')

print(df.head())