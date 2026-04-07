# 🚚 Supply Chain Logistics Optimizer

### **Business Problem**
"PuneFast Logistics" was experiencing unpredictable shipping costs and constant delivery delays. The operations team needed to know exactly which routes were causing the bottlenecks so they could optimize their Q2 delivery times.

### **The Solution**
I built an end-to-end data pipeline to ingest, clean, and analyze a messy legacy dataset containing over 500 delivery records. 

**Tech Stack:** Python, Pandas, NumPy, Matplotlib, Seaborn

### **Methodology (Data Cleaning & Engineering)**
Real-world data is rarely clean. This pipeline handled several critical data integrity issues:
1. **Inconsistent Text:** Standardized randomly capitalized city names using Pandas string methods.
2. **Missing Values:** Imputed missing delivery times (NaNs) using the route median.
3. **Outliers:** Filtered out impossible negative shipping costs and system-error anomalies.
4. **Feature Engineering:** Aggregated origin and destination data to calculate average delivery times and costs per unique route.

### **The Business Insight**
*The chart below highlights the Top 5 slowest shipping routes in the network.*

![Bottleneck Chart](bottlenecks_chart.png)

**Recommendation:** The data clearly shows that the Nagpur-centric routes (specifically intra-city Nagpur deliveries averaging 4.4 days) are the primary operational bottlenecks. I recommend an immediate audit of the Nagpur distribution center's internal processing workflow, as packages are likely being delayed in the warehouse rather than in transit.
