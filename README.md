# Credit Card Spending Analyzer
## 📌 The Problem
![Financial instutions automated categorization is frequently inaccurate](IncorrectInfo.png)
Financial institutions (like Discover) often provide CSV exports of transactions, but the automated categorization is frequently inaccurate or too broad. For example:

- **Inaccurate Labeling:** Prescriptions bought at Target or CVS being labeled as "Merchandise" instead of "Medical."

- **Cluttered Data:** Payments and internal transfers are included in the list, which bloats spending totals and ruins visual analysis.

- **Vague Descriptions:** Vendor names often include messy transaction codes (e.g., TMOBILE*AUTO PAY 800-937...) making it hard to group recurring bills effectively.

## 🚀 The Solution
This Python-based tool uses the Pandas and Matplotlib libraries to clean, re-categorize, and visualize personal spending data.

### Key Features:
- **Keyword Filtering:** Uses "Surgical Strikes" with .str.contains to find specific keywords in messy transaction descriptions and assign them to the correct custom category.

- **Data Sanitization:** Automatically filters out non-spending transactions (like "Thank You" credit card payments) and converts all spending to positive values for accurate summation.

- **Custom Logic:** Implements personal shopping habits into the logic (e.g., automatically re-labeling Target as "Medical Services" based on personal prescription history).

- **Visual Summary:** Generates a clean, percentage-based pie chart to see exactly where money is going at a glance.

## 🛠️ How It Works
**1. Data Cleaning.**
The program identifies and removes internal payments to ensure we are only looking at actual outflows:
```
df = df[~df['Description'].str.contains('Thank You', case=False)]
```
**2. Strategic Re-Categorization.**
Instead of relying on the bank's default categories, the script looks for specific vendors to build a custom budget view:
| Description Keyword | Assigned Category |
|------|----------|
| TMOBILE | Cell Phone |
| SAMS SCAN N GO | Groceries |
| NETFLIX | Subscriptions |
| TARGET | Medical Services |

**3. Visualization.**
Using Matplotlib, the data is aggregated by category and rendered into a formatted pie chart.

## 💻 Tech Stack
- **Python 3.13**

- **Pandas: For data manipulation and cleanup.**

- **Matplotlib: For generating the graphical spending summary.**

## 📈 Example Output
When the script runs, it prints a text-based summary to the console and generates a popup window showing the distribution of spending:
![The Console shows the breakdown of where you spend money](CLIView.png)
![The Chart shows a visual breakdown of where you spend money](ChartView.png)