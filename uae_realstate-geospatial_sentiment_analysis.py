# ==========================================
# 1. IMPORT LIBRARIES & CONFIGURATION
# ==========================================
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns
from wordcloud import WordCloud, STOPWORDS
from collections import Counter
import warnings


# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

# ==========================================
# 2. DATA LOADING & INITIAL INSPECTION
# ==========================================
df = pd.read_csv('data/uae_real_estate_2024.csv')

print(df.head())
print(df.tail())
print(df.info())
print(df.describe().T)

df.describe(include='all').plot(kind='bar')
plt.show()

# ==========================================
# 5. CORRELATION ANALYSIS
# ==========================================

# # Assuming df is already defined

# Filter for numerical data only for correlation
numeric_df = df.select_dtypes(include=['float64', 'int64'])

correlation_matrix = numeric_df.corr()

fig = px.imshow(correlation_matrix, text_auto=True, aspect="auto",
                title='Correlation Matrix',
                color_continuous_scale='RdBu_r')
fig.show()

print(df.isna().sum())

df=df.fillna(0)

print(df.duplicated().sum())

# Distribution of property prices
plt.figure(figsize=(10, 6))
sns.histplot(df['price'], bins=50, kde=True)
plt.title('Distribution of Property Prices')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.show()

print(df.columns.tolist())

# Assuming df is already defined and contains the data

# Define the columns you want to plot
columns = ['title',
           'displayAddress',
           'bathrooms',
           'bedrooms',
           'addedOn',
           'type',
           'price',
           'verified',
           'priceDuration',
           'sizeMin',
           'furnishing',
           'description']

# Iterate through each column and create a bar chart or histogram
for column in columns:
    try:
        if column not in df.columns:
            print(f"Column {column} does not exist in the DataFrame")
            continue

        # Check if the column is suitable for a bar chart
        if df[column].dtype == 'object' or df[column].dtype == 'str' or df[column].dtype.name == 'category'or df[column].dtype == 'bool' or df[column].dtype == 'int64':
            # Count the occurrences of each unique value
            column_counts = df[column].value_counts().reset_index()
            column_counts.columns = [column, 'count']

            # Create a bar chart using plotly.express
            fig = px.bar(
                column_counts,
                x=column,
                y='count',
                title=f'Distribution of {column}',

                labels={column: column, 'count': 'Count'},
                text='count'
            )

            # Update layout for better readability
            fig.update_layout(
                xaxis_title=column,
                yaxis_title='Count',
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                title_font=dict(size=18, family="Arial"),

                xaxis={'categoryorder': 'total descending'}

            )

            # Show the figure
            fig.show()

        elif df[column].dtype in ['int64', 'float64']:
            # Create a histogram for numerical columns
            fig = px.histogram(
                df,
                x=column,
                title=f'Distribution of {column}',
                labels={column: column, 'count': 'Count'}
            )

            # Update layout for better readability
            fig.update_layout(
                xaxis_title=column,
                yaxis_title='Count',

                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                title_font=dict(size=18, family="Arial")
            )

            # Show the figure
            fig.show()

    except Exception as e:
        print(f"Could not create plot for column {column}: {e}")

print(df)

# Example stopwords list, modify as needed
stop_words_list = set(STOPWORDS)

# Generate frequency counts from the 'business_category' column
counts = Counter(df["displayAddress"].dropna().apply(lambda x: str(x)))

# Generate the word cloud
wcc = WordCloud(
    background_color="black",
    width=1600, height=800,
    max_words=2000,
    stopwords=stop_words_list
)
wcc.generate_from_frequencies(counts)

# Display the word cloud
plt.figure(figsize=(10, 5), facecolor='k')
plt.imshow(wcc, interpolation='bilinear')
plt.axis("off")
plt.tight_layout(pad=0)
plt.show()

