import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df = pd.read_csv('FuelConsumption.csv')
print(df.head())

print(df.isnull().any())

sns.countplot(x='FUELTYPE', data=df)
plt.show()

sns.set_style('white')
sns.countplot(x='FUELTYPE', data=df)
plt.show()

sns.set_style('whitegrid')
sns.countplot(x='FUELTYPE', data=df)
plt.show()

sns.set_style('dark')
sns.countplot(x='FUELTYPE', data=df)
plt.show()

sns.set_style('darkgrid')
sns.countplot(x='FUELTYPE', data=df)
plt.show()

sns.set_style('ticks')
sns.countplot(x='FUELTYPE', data=df)
plt.show()

sns.set_style('white')
sns.countplot(x=df['FUELTYPE'], data=df)
sns.despine()
plt.show()

sns.set_style('whitegrid')
sns.countplot(x=df['FUELTYPE'],palette='winter')
plt.show()

sns.set_style('dark')
sns.countplot(x=df['FUELTYPE'],color='teal')
plt.show()

sns.set_style('whitegrid')
sns.set_context('talk')    
sns.countplot(x=df['FUELTYPE'],palette='summer')
plt.show()

sns.set_style('whitegrid')
sns.set_context('notebook')    
sns.countplot(x=df['FUELTYPE'],palette='autumn')
plt.show()

sns.set_style('whitegrid')
sns.set_context('poster',font_scale=0.8)    
sns.countplot(x=df['FUELTYPE'],palette='spring')
plt.xticks(rotation=45)
plt.show()