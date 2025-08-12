import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt
import os

# Path to your CSV file
csv_path = r"C:\Users\Computer\Desktop\Sales Forecasting\archive\Sample - Superstore.csv"

print(f"Loading CSV: {csv_path}")
df = pd.read_csv(csv_path, encoding='unicode_escape')

# Convert Order Date to datetime
df['Order Date'] = pd.to_datetime(df['Order Date'])

# Group by date and sum the sales
sales_data = df.groupby('Order Date')['Sales'].sum().reset_index()

# Prophet requires columns 'ds' and 'y'
sales_data = sales_data.rename(columns={'Order Date': 'ds', 'Sales': 'y'})

# Create and fit the model
model = Prophet()
model.fit(sales_data)

# Create a dataframe for future dates (365 days ahead)
future = model.make_future_dataframe(periods=365)
forecast = model.predict(future)

# Create an output folder for plots
output_dir = r"C:\Users\Computer\Desktop\Sales Forecasting\plots"
os.makedirs(output_dir, exist_ok=True)

# Plot 1: Forecast
fig1 = model.plot(forecast)
plt.title("Sales Forecast")
plt.savefig(os.path.join(output_dir, "sales_forecast.png"))
plt.show()

# Plot 2: Forecast Components
fig2 = model.plot_components(forecast)
plt.savefig(os.path.join(output_dir, "sales_components.png"))
plt.show()

print(f"Plots saved in: {output_dir}")
