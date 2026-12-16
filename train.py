import pandas as pd
import numpy as np
df = pd.read_csv('Salary.csv')

x = df[['Experience']]
y = df['Salary_Rupees']
from sklearn.linear_model import LinearRegression
LR = LinearRegression()
LR.fit(x,y)
print('b0 intercept:',LR.intercept_)
print('b1 slope:'LR.codef_)
