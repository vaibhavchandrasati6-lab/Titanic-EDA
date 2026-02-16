# ==============================
# Importing Required Libraries
# ==============================

import numpy as np                  # For numerical operations
import pandas as pd                 # For data manipulation and analysis
import matplotlib.pyplot as plt     # For data visualization
import seaborn as sns               # For advanced visualizations


# ==============================
# Loading the Dataset
# ==============================

# Reading Titanic dataset
# encoding_errors='ignore' helps avoid encoding-related issues
df = pd.read_csv('train.csv', encoding_errors='ignore')

# Display first 5 rows to understand data structure
print(df.head())

# Display column names present in dataset
print(df.columns)


# ==============================
# AGE COLUMN ANALYSIS (Numerical)
# ==============================

# Display statistical summary of Age column
print(df['Age'].describe())

# Plot histogram to understand Age distribution
plt.figure(figsize=(10,5))
print(df['Age'].hist(edgecolor='black', bins=5))

plt.title("Age Group Distribution")
plt.xlabel('Ages')
plt.grid(False)
plt.show()

# Count missing values in Age column
print(df['Age'].isnull().sum())


# ==============================
# FARE COLUMN ANALYSIS (Numerical)
# ==============================

# Display statistical summary of Fare column
print(df['Fare'].describe())

# Plot histogram for Fare distribution
plt.figure(figsize=(10,5))
print(df['Fare'].hist(edgecolor='black', bins=5))

plt.title("Fare Cost Distribution")
plt.xlabel('Fare')
plt.grid(False)
plt.show()

# Count missing values in Fare column
print(df['Fare'].isnull().sum())


# ==============================
# SEX COLUMN ANALYSIS (Categorical)
# ==============================

# Countplot to show number of Male vs Female passengers
plt.figure(figsize=(10,5))
sns.countplot(x='Sex', data=df)

plt.title("Male and Female Passengers")
plt.xlabel('Gender')
plt.show()

# Count missing values in Sex column
print(df['Sex'].isnull().sum())


# ==============================
# SURVIVED COLUMN ANALYSIS (Target Variable)
# ==============================

# Countplot to show survival distribution
plt.figure(figsize=(10,5))
sns.countplot(x='Survived', data=df)

plt.title('Passenger Survival Distribution')
plt.show()

# Count missing values in Survived column
print(df['Survived'].isnull().sum())


# ==============================
# PASSENGER CLASS ANALYSIS
# ==============================

# Countplot to show travel class distribution (1st, 2nd, 3rd)
plt.figure(figsize=(10,5))
sns.countplot(x='Pclass', data=df)

plt.title('Passenger Travel Class')
plt.show()

# Count missing values in Pclass column
print(df['Pclass'].isnull().sum())


# ==============================
# SIBSP COLUMN ANALYSIS
# (Number of Siblings/Spouses aboard)
# ==============================

plt.figure(figsize=(10,5))
sns.countplot(x='SibSp', data=df)

plt.title("Number of Siblings/Spouses")
plt.show()

# Count missing values
print(df['SibSp'].isnull().sum())


# ==============================
# PARCH COLUMN ANALYSIS
# (Number of Parents/Children aboard)
# ==============================

plt.figure(figsize=(10,5))
sns.countplot(x='Parch', data=df)

plt.title('Number of Parents and Children')
plt.show()

# Count missing values
print(df['Parch'].isnull().sum())


# ==============================
# EMBARKED COLUMN ANALYSIS
# (Port of Boarding)
# ==============================

plt.figure(figsize=(10,5))
sns.countplot(x='Embarked', data=df)

plt.title('Port of Embarkation')
plt.show()

# Count missing values
print(df['Embarked'].isnull().sum())
