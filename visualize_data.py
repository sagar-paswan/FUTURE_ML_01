import pandas as pd
import matplotlib.pyplot as plt

# Load the same CSV as before
file_path = r"C:\Users\Computer\Desktop\Sales Forecasting\archive\Sample - Superstore.csv"
df = pd.read_csv(file_path, encoding='latin1')

# Step 1: Convert 'Order Date' to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Step 2: Group by date and sum sales
daily_sales = df.groupby('Order Date')['Sales'].sum().reset_index()

# Step 3: Plot sales trend
plt.figure(figsize=(12, 6))
plt.plot(daily_sales['Order Date'], daily_sales['Sales'], color='blue')
plt.title('Daily Sales Over Time')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.grid(True)
plt.show()
