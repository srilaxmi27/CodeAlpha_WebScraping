import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# TASK:
# Exploratory Data Analysis (EDA)

# ---------------------------------------------------
# TASK LINE:
# "Identify and collect relevant datasets from public web pages"
# ---------------------------------------------------
# Here we are loading the dataset that was created
# from the web scraping task using BeautifulSoup.

df = pd.read_csv("books_data.csv")

# ---------------------------------------------------
# TASK LINE:
# "Explore the data structure, including variables and data types"
# ---------------------------------------------------
# head() displays first 5 rows of dataset

print(df.head())

# info() shows:
# - column names
# - data types
# - number of non-null values

print(df.info())

# ---------------------------------------------------
# TASK LINE:
# "Detect potential data issues or problems"
# ---------------------------------------------------
# Checking for missing/null values in dataset

print(df.isnull().sum())

# ---------------------------------------------------
# TASK LINE:
# "Detect potential data issues or problems"
# ---------------------------------------------------
# Price column contains £ symbol.
# Removing symbol to convert data into numeric format.

df['Price'] = df['Price'].str.replace('Â£', '', regex=False)

# Converting datatype from string/object to float
df['Price'] = df['Price'].astype(float)


# ---------------------------------------------------
# TASK LINE:
# "Ask meaningful questions about the dataset before analysis"
# ---------------------------------------------------
# Questions:
# 1. What is the average price of books?
# 2. How are book prices distributed?
# 3. Are there very expensive books?

# ---------------------------------------------------
# TASK LINE:
# "Test hypotheses and validate assumptions using statistics"
# ---------------------------------------------------
# describe() gives:
# - mean
# - minimum
# - maximum
# - standard deviation

print(df.describe())

# Calculating average book price

average_price = df['Price'].mean()

print("Average Price:", average_price)

# ---------------------------------------------------
# TASK LINE:
# "Identify trends, patterns and anomalies within the data"
# ---------------------------------------------------
# Histogram helps identify:
# - common price ranges
# - distribution pattern
# - unusually high/low prices

sns.histplot(df['Price'], bins=10)

plt.title("Price Distribution")
plt.xlabel("Price")
plt.ylabel("Count")

plt.show()