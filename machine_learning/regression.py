import numpy as np
import pandas as pd

iklan=pd.read_csv("Company_data.csv")
iklan

iklan.shape

iklan.info()
import matplotlib.pyplot as plt
import seaborn as sns

sns.pairplot(iklan,x_vars=['TV','Radio','Newspaper'],
             y_vars='Sales',size=4,aspect=1,kind='scatter')
plt.show()

x=iklan['TV']
y=iklan['Sales']

from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(x,y,train_size=0.7,test_size=0.3,random_state=100)

x_train
y_train

import statsmodels.api as sm
x_train_sm=sm.add_constant(x_train)
lr=sm.OLS(y_train,x_train_sm).fit()
lr.params

plt.scatter(x_train,y_train)
plt.plot(x_train,6.948+0.054*x_train,'r')
plt.show()

x_test_sm=sm.add_constant(x_test)
y_test_pred=lr.predict(x_test_sm)
y_test_pred