import pandas as pd
df = pd.read_csv('test.csv')
print(df.head())

print(df['Mes'].value_counts())

print(df.sort_values(by='Personal_Promedio', ascending=False))

print(df['Personal_Promedio'].sum())

print(df.query('Personal_Promedio == 48'))
print(df.query('Personal_Promedio != 48'))

# Visualización de datos
personalCount = df['Personal_Promedio'].value_counts()
personalCount = personalCount.sort_index()
personalCount.plot.bar()
import matplotlib.pyplot as plt
plt.show()

print(df.query('Personal_Promedio == Personal_Promedio.max()'))
