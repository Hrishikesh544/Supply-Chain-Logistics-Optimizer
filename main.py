import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import seaborn as sns

# Set seed so we get the exact same random mess
np.random.seed(42)
num_records = 500

# 1. Messy City Names (Inconsistent capitalization and spaces)
cities = ['Pune', 'mumbai', ' NAGPUR', 'Nashik', 'PUNE', 'Mumbai ']
origins = np.random.choice(cities, num_records)
destinations = np.random.choice(cities, num_records)

# 2. Messy Dates (Strings instead of datetime)
base_date = datetime(2024, 1, 1)
dispatch_dates = [(base_date + timedelta(days=np.random.randint(0, 60))).strftime('%Y-%m-%d') for _ in range(num_records)]

# 3. Delivery times with missing values (NaN) to simulate system errors
# We use a normal distribution to get realistic days, then randomly punch 50 holes in it.
delivery_days = np.random.normal(loc=3, scale=1.5, size=num_records)
delivery_days[np.random.choice(num_records, 50, replace=False)] = np.nan 

# 4. Shipping costs with crazy outliers and negative numbers
shipping_costs = np.random.randint(100, 1000, num_records)
shipping_costs[10] = -500      # Impossible negative cost
shipping_costs[25] = 999999    # Massive system error outlier

# Create the DataFrame
logistics_df = pd.DataFrame({
    'Tracking_ID': np.arange(1001, 1001 + num_records),
    'Origin': origins,
    'Destination': destinations,
    'Dispatch_Date': dispatch_dates,
    'Delivery_Days': delivery_days,
    'Shipping_Cost_INR': shipping_costs
})

# 5. Inject some duplicate rows to make it truly messy
duplicates = logistics_df.sample(15) 
logistics_df = pd.concat([logistics_df, duplicates], ignore_index=True)

# Shuffle the dataset so duplicates are hidden throughout
logistics_df = logistics_df.sample(frac=1, random_state=42).reset_index(drop=True)

print("Messy Logistics Data Generated!")
print("-" * 40)
print(logistics_df.head(10))
print("-" * 40)
print(logistics_df.head())

#########################################################################
#Data cleaning
# 1. Remove Duplicates
# We keep the first instance and drop the rest.
clean_df = logistics_df.drop_duplicates().copy()

# 2. Fix Inconsistent Text (Cities)
# .str.strip() removes hidden spaces at the start/end.
# .str.title() makes the first letter capitalized and the rest lowercase.
clean_df['Origin'] = clean_df['Origin'].str.strip().str.title()
clean_df['Destination'] = clean_df['Destination'].str.strip().str.title()

# 3. Fix Data Types
# Convert the text string into a real Datetime object so we can do time math later.
clean_df['Dispatch_Date'] = pd.to_datetime(clean_df['Dispatch_Date'])

# 4. Handle Missing Values (NaN)
# We calculate the median delivery time and fill the empty spots with it.
median_days = clean_df['Delivery_Days'].median()
clean_df['Delivery_Days'] = clean_df['Delivery_Days'].fillna(median_days)

# 5. Remove Impossible Outliers (Filtering via Boolean Indexing)
# We only keep rows where the cost is greater than 0 AND less than a reasonable maximum (e.g., 5000 INR)
clean_df = clean_df[(clean_df['Shipping_Cost_INR'] > 0) & (clean_df['Shipping_Cost_INR'] < 5000)]

print("Data Cleaned Successfully!")
print("-" * 40)
print(clean_df.info())
print("-" * 40)
print("Cleaned City Names Check:")
print(clean_df['Origin'].unique())

#########################################################################################
#Data visualisations


# 1. Feature Engineering: Create a single "Route" column
clean_df['Route'] = clean_df['Origin'] + " to " + clean_df['Destination']

# 2. Aggregation: Find average time, average cost, and total shipments per route
route_stats = clean_df.groupby('Route').agg(
    Avg_Delivery_Days=('Delivery_Days', 'mean'),
    Avg_Shipping_Cost=('Shipping_Cost_INR', 'mean'),
    Total_Shipments=('Tracking_ID', 'count')
).reset_index()

# 3. Filter: Only look at routes that have a decent sample size (at least 5 shipments)
route_stats = route_stats[route_stats['Total_Shipments'] >= 5]

# 4. Sort: Find the Top 5 SLOWEST routes
slowest_routes = route_stats.sort_values(by='Avg_Delivery_Days', ascending=False).head(5)

# 5. Visualization: The Business Insight
plt.figure(figsize=(10, 6))
plt.title('Critical Bottlenecks: Top 5 Slowest Shipping Routes', fontsize=14, fontweight='bold')

# Create a horizontal bar chart
sns.barplot(
    data=slowest_routes, 
    x='Avg_Delivery_Days', 
    y='Route', 
    palette='Reds_r' # Red signifies a problem/delay
)

plt.xlabel('Average Delivery Time (Days)')
plt.ylabel('Shipping Route')

# Add the actual numbers inside the bars so the manager doesn't have to guess
for index, value in enumerate(slowest_routes['Avg_Delivery_Days']):
    plt.text(value - 0.4, index, f'{value:.1f} days', color='white', va='center', fontweight='bold')

plt.tight_layout()
plt.show()