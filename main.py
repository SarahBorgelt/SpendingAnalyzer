# To begin, we must import the Pandas library. To simplify it, I've renamed it as pd.
import pandas as pd

# We must also import Matplotlib (specifically the pyplot sub-module). This will enable
# us to make plots/graphs. To simply, I've renamed it plt.
import matplotlib.pyplot as plt

# The next step is to assign DataFrame (df) the value of pandas read Excel function for the
# data.xlsx file. A DataFrame is essentially a "Python Version" of an Excel spreadsheet.
# The data.xlsx file will need to be in the project root for the program to work correctly.
df = pd.read_csv('/Users/sarahborgelt/Desktop/Visual Studio Code/SpendAnalysis/spendingdata.csv')

# Because we are only analyzing spend, we want to remove payments from the DataFrame
df = df[~df['Description'].str.contains('Thank You', case=False, na=False)]

# We will make the amounts always be positive when we show our spending.
df['Amount'] = df['Amount'].abs()

# I did not like the default breakdown given by Discover. I've noticed that their categories
# are not always correct based on purchases. For example, my prescription shows as merchandise
# instead of medical services. Because of this my program is editing it to show the level
# of breakdown I wish to see.

df.loc[df['Description'].str.contains('TMOBILE', case=False, na=False), 'Category'] = 'Cell Phone'
df.loc[df['Description'].str.contains('Thrift', case=False, na=False), 'Category'] = 'Shopping'
df.loc[df['Description'].str.contains('Park', case=False, na=False), 'Category'] = 'Parking'
df.loc[df['Description'].str.contains('Sams', case=False, na=False), 'Category'] = 'Cell Phone'
df.loc[df['Description'].str.contains('Ebay', case=False, na=False), 'Category'] = 'Shopping'
df.loc[df['Description'].str.contains('Netflix', case=False, na=False), 'Category'] = 'Subscriptions'
df.loc[df['Description'].str.contains('SAMS SCAN N GO', case=False, na=False), 'Category'] = 'Groceries'
df.loc[df['Description'].str.contains('OPLATES', case=False, na=False), 'Category'] = 'License Plates'
df.loc[df['Description'].str.contains('KOHL', case=False, na=False), 'Category'] = 'Shopping'
df.loc[df['Description'].str.contains('Salon', case=False, na=False), 'Category'] = 'Hair Maintenance'
df.loc[df['Description'].str.contains('ANIMALMEDICALCENTE', case=False, na=False), 'Category'] = 'Animal Care'
df.loc[df['Description'].str.contains('MEIJER', case=False, na=False), 'Category'] = 'Groceries'
df.loc[df['Description'].str.contains('WALMART', case=False, na=False), 'Category'] = 'Groceries'
df.loc[df['Description'].str.contains('Kroger', case=False, na=False), 'Category'] = 'Groceries'
df.loc[df['Description'].str.contains('Prime Video', case=False, na=False), 'Category'] = 'Travel/ Entertainment'
df.loc[df['Description'].str.contains('Chewy', case=False, na=False), 'Category'] = 'Animal Care'
df.loc[df['Description'].str.contains('Petsmart', case=False, na=False), 'Category'] = 'Animal Care'
df.loc[df['Description'].str.contains('Google One', case=False, na=False), 'Category'] = 'Subscriptions'
df.loc[df['Description'].str.contains('WILGING ROUSH ANDAMP', case=False, na=False), 'Category'] = 'Tax Preparation Services'
df.loc[df['Description'].str.contains('Otherworld', case=False, na=False), 'Category'] = 'Travel/ Entertainment'
df.loc[df['Description'].str.contains('CVS', case=False, na=False), 'Category'] = 'Medical Services'
df.loc[df['Description'].str.contains('OH BUREAU MOTOR', case=False, na=False), 'Category'] = 'Drivers License Renewal'
df.loc[df['Description'].str.contains('SKATE ZONE 71', case=False, na=False), 'Category'] = 'Travel/ Entertainment'

# I should note that I am labeling Target as medical services because this is where I get my prescriptions
# from and I seldom shop at Target for any other purpose.
df.loc[df['Description'].str.contains('Target', case=False, na=False), 'Category'] = 'Medical Services'

# On a similar note, I also want to replace the Merchandise category with Shopping due to personal preference
df['Category'] = df['Category'].replace('Merchandise', 'Shopping')

# I want the summary to be equal to the DataFrame as grouped by the category and sum of amounts. Then
# I want to print the summary to the console.
summary = df.groupby('Category')['Amount'].sum()

print('Category Totals')

print(summary)

# On a similar note, I also want to create a pie chart to represent the spending by category
# and to provide a visual aid. We are going to take the data stored in summary
# and plot it. The autopct stands for autopercentage. The 1.1f is a fractional code. In this
# case, it means show the number as a decimal with one digit after the decimal point.
# The pie chart will be called 'Spending by Category'
summary.plot(kind='pie', autopct='%1.1f%%')
plt.title('Spending by Category')

# Hides the vertical 'Amount' label for a cleaner look
plt.ylabel('')

# Lastly, execute/show the chart created.
plt.show()