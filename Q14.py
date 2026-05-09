"""Q14. Create a line chart using Matplotlib to display monthly sales data of a company. Add title, labels, legend,
and grid for better visualization.
"""
import matplotlib.pyplot as plt
# Sample monthly sales data
months = ['January', 'February', 'March', 'April', 'May', 'June']
sales = [1500, 1800, 1200, 2200, 2000, 2500]
# Create a line chart
plt.figure(figsize=(10, 5))
plt.plot(months, sales, marker='o', linestyle='-', color='b', label='Sales')
# Add title and labels
plt.title('Monthly Sales Data')
plt.xlabel('Months')
plt.ylabel('Sales ($)')
# Add legend and grid
plt.legend()
plt.grid()
# Display the chart
plt.show()

