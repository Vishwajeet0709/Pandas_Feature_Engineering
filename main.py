import numpy as np
import pandas as pd
df = pd.read_csv("Countries.csv")
print(df.head())
print(df.shape)
df.columns
#print(df.info())
#print(df.describe())

# Question 1. which country has the highest population
print("Question 1. which country has the highest population")
print(df[df['population'] == df['population'].max()][['country','population']])

# Question 2. what is the capital of the country with highest population
print("\nQuestion 2. what is the capital of the country with highest population")
print(df[df['population'] == df['population'].max()][['country','population','capital_city']])

# Question 3. which country has the least population
print("\nQuestion 3. which country has the least population")
print(df[df['population'] == df['population'].min()][['country','population']])

# Question 4. what is the capital of the country with least population
print("\nQuestion 4. what is the capital of the country with least population")
print(df[df['population'] == df['population'].min()][['country','population','capital_city']])

# Question 5. give me top 5 countries with highest democratic score
print('\nQuestion 5. give me top 5 countries with highest democratic score')
print(df.sort_values(by = 'democracy_score', ascending = False).head()[['country','democracy_score']])

# Question 6. how many total regions are there
print("\nQuestion 6. how many total regions are there")
print(df['region'].value_counts().count())

# Question 7. how many countries lie in Eastern Europe region
print("\nQuestion 7. how many countries lie in Eastern Europe region")
print(df[df['region'] == 'Eastern Europe']['country'])

# Question 8. who is the political leader of the 2nd highest populated country
print("\nQuestion 8. who is the political leader of the 2nd highest populated country")
print(df[df['population'] == df['population'].nlargest(2).iloc[1]]['political_leader'])

# Question 9. how many countries are there whoes political leaders are unknown
print("\nQuestion 9. how many countries are there whoes political leaders are unknown")
print(df[df['political_leader'].isna()]['country'].count())

# Question 10. how many country have Republic in their full name
print('\nQuestion 10 . how many country have Republic in their full name')
count = 0
def Counting(txt):
    global count
    if 'republic' in txt.lower():
        count += 1
    return txt
df['country_long'] = df['country_long'].apply(Counting)
print(count)

# Question 11. which country in african region has highest population
print("\nQuestion 11. which country in african region has highest population")
africa_df = df[df['continent'] == 'Africa']
print(africa_df[africa_df['population'] == africa_df['population'].max()]['country'])