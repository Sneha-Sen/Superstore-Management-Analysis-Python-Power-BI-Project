import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("Superstore_Management_System.csv")
'''
print(df.head())
print(df.tail())
print(df.dtypes)
print(df.columns)
print(df.shape)
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.duplicated().sum())

df['Order Date']=pd.to_datetime(df['Order Date'],format='%d-%m-%Y')
df['Ship Date']=pd.to_datetime(df['Ship Date'],format='%d-%m-%Y')
#print(df.dtypes)

categorical_cols=['Customer Segment','Category','Region','Payment Mode','Delivery Status','Auto Reorder']
for col in categorical_cols:
    print(df[col].value_counts())
    plt.figure(figsize=(6,6))
    df[col].value_counts().plot(kind='bar')
    plt.title(f'Distribution of {col}')
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

numerical_col=['Quantity','Unit Price','Discount (%)','Sales Amount','Cost Price','Profit','Stock Left','Reorder Quantity']

for col in numerical_col:
    print(f'{col}')
    print(f'Mean:{df[col].mean():.2f}')
    print(f'Median:{df[col].median():.2f}')
    print(f'Std Dev:{df[col].std():.2f}')
    print(f'Min:{df[col].min():.2f}')
    print(f'Max:{df[col].max():.2f}')
    plt.figure(figsize=(6,6))
    plt.subplot(1,2,1)
    df[col].hist(bins=30,alpha=0.7)
    plt.title(f'Distribution of {col}')

    plt.subplot(1,2,2)
    df.boxplot(column=col)
    plt.title(f'Boxplot of {col}')
    
    plt.tight_layout()
    plt.show()

Category_performance=df.groupby('Category').agg({'Sales Amount':'sum','Profit':'sum','Order ID':'count'}).rename(columns={'Order ID':'Order Count'})
#print(Category_performance)
Category_performance['profit margin']=(Category_performance['Profit']/Category_performance['Sales Amount'])*100

fig,axes = plt.subplots(2,2, figsize=(15,12))
Category_performance['Sales Amount'].plot(kind='bar',ax=axes[0,0],alpha=0.7)
axes[0,0].set_title('Total Sales By Category')
axes[0,0].tick_params(axis='x',rotation=30)

Category_performance['Profit'].plot(kind='bar',ax=axes[0,1],alpha=0.7)
axes[0,1].set_title('Total Profit By Category')
axes[0,1].tick_params(axis='x',rotation=30)

Category_performance['profit margin'].plot(kind='bar',ax=axes[1,0],alpha=0.7)
axes[1,0].set_title('Profit Margin By Category')
axes[1,0].tick_params(axis='x',rotation=30)

Category_performance['Order Count'].plot(kind='bar',ax=axes[1,1],alpha=0.7)
axes[1,1].set_title('Order Count By Category')
axes[1,1].tick_params(axis='x',rotation=30)
plt.tight_layout()
plt.show()

Regional_performance=df.groupby('Region').agg({'Sales Amount':'sum','Profit':'sum','Order ID':'count'}).rename(columns={'Order ID':'Order Count'})
print(Regional_performance)
Regional_performance['profit margin']=(Regional_performance['Profit']/Regional_performance['Sales Amount'])*100

plt.figure(figsize=(12,8))
plt.subplot(2,2,1)
Regional_performance['Sales Amount'].plot(kind='pie',autopct='%1.1f%%')
plt.title('Sales Distribution By region')

plt.subplot(2,2,2)
Regional_performance['Profit'].plot(kind='pie',autopct='%1.1f%%')
plt.title('Profit Distribution By region')

plt.subplot(2,2,3)
sns.barplot(x=Regional_performance.index,y='Order Count',data=Regional_performance)
plt.title('Order Count By region')
plt.xticks(rotation=30)

plt.subplot(2,2,4)
sns.barplot(x=Regional_performance.index,y='profit margin',data=Regional_performance)
plt.title('Profit margin By region')
plt.xticks(rotation=30)
plt.show()

df['Order Month']=df['Order Date'].dt.to_period('M')
df['Order Year']=df['Order Date'].dt.year
df['Order Month_Num'] = df['Order Date'].dt.month
df['Delivery Days'] = (df['Ship Date'] - df['Order Date']).dt.days

Monthly_Trend =df.groupby('Order Month').agg({'Sales Amount':'sum','Profit':'sum','Order ID':'count'}).rename(columns={'Order ID':'Order Count'})

print(Monthly_Trend)

plt.figure(figsize=(15,10))
plt.subplot(3,1,1)
Monthly_Trend['Sales Amount'].plot(kind='line',marker='o')
plt.title('Monthly Sales Trend')
plt.ylabel('Sales amount')
plt.grid(True)
plt.subplot(3,1,2)
Monthly_Trend['Profit'].plot(kind='line',marker='o')
plt.title('Monthly Profit Trend')
plt.ylabel('Profit')
plt.grid(True)
plt.subplot(3,1,3)
Monthly_Trend['Order Count'].plot(kind='line',marker='o')
plt.title('Monthly Order Count Trend')
plt.ylabel('Order Count')
plt.grid(True)

plt.tight_layout()
plt.show()

numerical_df=df[['Quantity','Unit Price','Discount (%)','Sales Amount','Cost Price','Profit']]
plt.figure(figsize=(10,8))
sns.heatmap(numerical_df.corr(),annot=True)
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.show()
'''
# Outlier detection using IQR for key metrics
num_cols = ['Sales Amount','Profit','Discount (%)','Unit Price']
for col in num_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    df[f'{col}_Outlier'] = ((df[col] < lower) | (df[col] > upper)).astype(int)
    print(df[f'{col}_Outlier'])
#Key Insights
total_sales=df['Sales Amount'].sum()
total_profit=df['Profit'].sum()
total_orders=df['Order ID'].nunique()
avg_profit_margin= (total_profit/total_sales)*100
print('Total Sales:',total_sales)
print('Total Profit:',total_profit)
print('Total Orders:',total_orders)
print('Avg_profit_margin:',avg_profit_margin)


