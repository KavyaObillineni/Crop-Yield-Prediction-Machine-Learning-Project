
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Read dataset
df=pd.read_csv("crop_yield_dataset.csv.xls")


#Basic Insepction of the data
df

df.shape

df.head()

df.tail()

df.columns

df.describe()

df.info()

df.dtypes

df.duplicated().sum()

df.drop_duplicates(inplace=True)

df.isnull().sum()

#Droping the columns having more than 50% of null values
threshold = len(df)*0.5
df.columns

df = df.dropna(thresh = threshold, axis = 1)
df.columns

#fixing the inconsistent format of your data

df.columns

# To replace the index values or empty place
df.columns = df.columns.str.lower().str.replace(" " , "_")

df.columns

#dealing with null values
df.isnull().sum()

df.dtypes

df.columns

df["domain_code"].unique()

df["domain"].unique()

df["area_code"].unique()

df["area"].unique()

df["element_code"].unique()

df["element"].unique()

df["item_code"].unique()

df["item"].unique()

df["year_code"].unique()

df["year"].unique()

df["unit"].unique()

df["value"].unique()

df["avg_temp"].unique()

df.shape

#Fill the categorical columns with mode
cat_cls = df.select_dtypes(include = 'str').columns
cat_cls

for col in cat_cls :
  df[col] = df[col].fillna(df[col].mode()[0])

#
df.isnull().sum()

#null values are filled with mode
df['value']=df['value'].astype(object)

df.dtypes

#grouping all numerical columns
numerical_cols = df.select_dtypes(include= "number").columns
numerical_cols

#Checking Outliers for numerical columns
for col in numerical_cols :
  plt.figure(figsize=(5,6))
  sns.boxplot(data = df , y = df[col])
  plt.title(f"Box plot is {col}")

#Replacing the null values with Mean of the columns which doesn't contain outliers
df['area_code']=df['area_code'].fillna(df['area_code'].mean())

df['element_code']=df['element_code'].fillna(df['element_code'].mean())

df['year_code']=df['year_code'].fillna(df['year_code'].mean())

df['year']=df['year'].fillna(df['year'].mean())


#Replacing the null values with median of the columns which contain outliers
df['item_code']=df['item_code'].fillna(df['item_code'].median())

df['avg_temp']=df['avg_temp'].fillna(df['avg_temp'].median())

#coverting target column from object to int datatype
df['value']=df['value'].astype(int)


#checking outliers in target column
plt.figure(figsize=(6,5))
sns.boxplot(df['value'])
plt.title('Boxplot of value')
plt.show()


#filling null values for target column with median
df['value']=df['value'].fillna(df['value'].median())

df.isnull().sum()

#outliers for value column
Q1 = df["value"].quantile(0.25)
Q3 = df["value"].quantile(0.75)
Q1, Q3

IQR = Q3 - Q1
IQR

lower_limit = Q1- 1.5*IQR
upper_limit = Q3 + 1.5*IQR
lower_limit , upper_limit

df.shape

#to remove outliers
df = df[(df["value"] >= lower_limit) & (df["value"] <= upper_limit)]

df.shape

# Filter dataset for India only
# Filter dataset for India only
df = df[df['area'] == 'India']

print("India dataset loaded successfully!")
print(df.shape)

# Separate input and output
x = df.drop('value', axis=1)
y = df['value']

# Encode categorical columns
x_encoded = pd.get_dummies(
    x,
    columns=['domain_code', 'domain', 'element', 'item', 'unit'],
    drop_first=True
)

print("India data preprocessing completed!")
print(x_encoded.shape)

#ML
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score,mean_absolute_error,mean_squared_error,root_mean_squared_error

# define x and y
x = df.drop(columns=['value'])
y = df['value']

#split the data into train and test
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

# train---->80%
# test----->20%

# Randomly split

x_train.shape

x_test.shape

y_train.shape

y_test.shape

pd.get_dummies

# Select and encode categorical features
x_encoded = pd.get_dummies(x, columns=['domain_code', 'domain', 'area', 'element', 'item', 'unit'], drop_first=True)

# Verify new shapes
print("New x_train shape:", x_train.shape)
print("New x_test shape:", x_test.shape)

#create model
model=LinearRegression()

# Split the encoded features (x_encoded) into train and test sets to ensure all inputs are numeric
x_train, x_test, y_train, y_test = train_test_split(x_encoded, y, test_size=0.2, random_state=42)

# Apply model
model.fit(x_train, y_train)

# prediction
y_pred=model.predict(x_test)

# compare acutal value and prediction values

Compare=pd.DataFrame({
    'Actual Values':y_test,
    'Predicated values':y_pred
})
Compare

# model evaluation
r2_score=r2_score(y_test,y_pred)
print('R2 Score :',r2_score)


# Use the specific 'avg_temp' column on the x-axis instead of the entire multi-column DataFrame
plt.figure(figsize=(5,3))
plt.scatter(x_test['avg_temp'], y_test, color='red', label='Actual')
plt.scatter(x_test['avg_temp'], y_pred, color='green', label='Predicted', alpha=0.5)
plt.xlabel('avg_temp')
plt.ylabel('value')
plt.title('avg_temp vs Crop Value')
plt.legend()
plt.show()

#or 
plt.figure(figsize=(8, 5))
plt.scatter(x_test['avg_temp'], y_test, color='red', alpha=0.3, label='Actual Data')
plt.plot(color='blue', linewidth=3, label='Best Fit Line (Trend)')
plt.scatter(x_test['avg_temp'], y_pred, color='green', alpha=0.1, label='Predicted Points')
plt.xlabel('avg_temp')
plt.ylabel('value')
plt.title('Best Fit Trend Line for avg_temp vs Crop Value')
plt.legend()
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()

# Save model
import joblib
joblib.dump(model, "crop_yield_model.pkl")

print("Model saved successfully!")

