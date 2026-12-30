import pandas as pd

# 1. What is the total sales amount of coffee?
coffee_sales = df[df['Item'] == 'Coffee']['Amount'].sum()
print("Total coffee sales:", coffee_sales)

# 2. How many bills are for coffee?
coffee_bills = df[df['Item'] == 'Coffee']['BillNo'].nunique()
print("Number of coffee bills:", coffee_bills)

# 3. Which 3 bills are the biggest?
biggest_bills = (
    df.groupby('BillNo')['Amount']
    .sum()
    .sort_values(ascending=False)
    .head(3)
)
print("Top 3 biggest bills:")
print(biggest_bills)

# 4. How much money came from drinks?
drink_sales = df[df['Category'] == 'Drinks']['Amount'].sum()
print("Total drinks sales:", drink_sales)

# 5. How many Friday bills are above 100?
friday_bills = df[
    (df['Day'] == 'Friday') &
    (df['Amount'] > 100)
]['BillNo'].nunique()

print("Friday bills above 100:", friday_bills)
