"""Q22. Read sales data from a CSV file using Pandas and plot a bar chart representing product-wise sales using
Matplotlib.
"""
import pandas as pd
import matplotlib.pyplot as plt
def plot_sales_data(file_path):
    # Read sales data from CSV file
    df = pd.read_excel("C:\\Users\\Lenovo\\Downloads\\sales_data.xlsx")

    # Group by product and calculate total sales
    product_sales = df.groupby('Product')['Sales'].sum()

    # Create a bar chart
    plt.figure(figsize=(10, 5))
    product_sales.plot(kind='bar', color='skyblue')

    # Add title and labels
    plt.title('Product-wise Sales')
    plt.xlabel('Product')
    plt.ylabel('Total Sales ($)')

    # Add grid for better visualization
    plt.grid(axis='y')

    # Display the chart
    plt.show()
# Example usage:
# Assuming 'sales_data.csv' contains sales data with columns: Product, Sales
file_path = 'sales_data.csv'
plot_sales_data(file_path)

"""
Output:
A bar chart will be displayed showing the total sales for each product.
"""