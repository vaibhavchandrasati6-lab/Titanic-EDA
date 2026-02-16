# 🚢 Titanic Dataset — Exploratory Data Analysis (EDA)

A beginner-friendly Exploratory Data Analysis (EDA) project on the famous Titanic dataset.
This project focuses on understanding passenger demographics, fare distribution, travel class patterns, and survival-related features using Python data analysis libraries.

The objective is to practice **data cleaning, visualization, and statistical understanding** — which are essential skills for any aspiring Data Scientist or Data Analyst.

---

## 📌 Project Objective

The main goals of this project are:

* Understand the structure of the dataset
* Perform univariate analysis on numerical and categorical features
* Identify missing values
* Explore distributions using visualizations
* Extract meaningful insights from passenger data

---

## 📂 Dataset Information

The dataset contains information about passengers aboard the Titanic, including:

* Passenger demographics
* Ticket fare
* Travel class
* Family relationships
* Boarding port
* Survival status

Common columns include:

* Survived → Survival (0 = No, 1 = Yes)
* Pclass → Ticket class
* Sex → Gender
* Age → Passenger age
* Fare → Ticket fare
* SibSp → Number of siblings/spouses aboard
* Parch → Number of parents/children aboard
* Embarked → Port of embarkation

---

## 🛠️ Technologies Used

* Python
* NumPy
* Pandas
* Matplotlib
* Seaborn

---

## 📊 Analysis Performed

### 1️⃣ Data Loading & Exploration

* Loaded dataset using Pandas
* Viewed dataset structure
* Checked column names

### 2️⃣ Numerical Feature Analysis

The following numerical columns were analyzed:

* Age
* Fare

Steps performed:

* Descriptive statistics
* Histogram visualization
* Missing value detection

### 3️⃣ Categorical Feature Analysis

The following categorical columns were analyzed:

* Sex
* Survived
* Pclass
* SibSp
* Parch
* Embarked

Steps performed:

* Countplot visualizations
* Frequency distribution
* Missing value detection

---

## 🔍 Key Insights

Some initial observations from the dataset:

* Passenger ages vary widely with some missing values present.
* Fare distribution is right-skewed, indicating some passengers paid significantly higher fares.
* Majority of passengers traveled in 3rd class.
* Male passengers were more than female passengers.
* Survival distribution shows that more passengers did not survive compared to those who survived.
* Some missing values exist in Age and Embarked columns.

---

## 📈 Example Visualizations

The project includes:

* Histograms for numerical features
* Countplots for categorical features
* Distribution analysis for survival and demographics

---

## 🚀 Learning Outcomes

Through this project, the following skills were practiced:

* Data handling using Pandas
* Data visualization using Matplotlib & Seaborn
* Understanding feature distributions
* Identifying missing data
* Exploratory data analysis workflow

---

## 📁 Project Structure

```
Titanic-EDA/
│── train.csv
|__ iamges
│── titanic_analysis.py   (or .ipynb)
│── README.md
```

---

## 🔮 Future Improvements

Possible next steps for this project:

* Bivariate analysis with survival comparison
* Feature engineering (Family size, Age groups)
* Correlation analysis
* Machine learning model for survival prediction

---

## 👨‍💻 Author

Vaibhav Chandra Sati

Aspiring Data Scientist | Learning Python, Data Analysis & Machine Learning

---

## ⭐ Conclusion

This project demonstrates the fundamental process of Exploratory Data Analysis on a real-world dataset.
It serves as a strong foundation for moving toward advanced analytics and machine learning projects.

---

If you found this project helpful, feel free to ⭐ the repository.
