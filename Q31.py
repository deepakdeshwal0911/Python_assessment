'''Q31. Plot a pie chart showing market share of different smartphone brands and highlight the brand with
maximum market share.'''
import matplotlib.pyplot as plt
# Sample market share data for smartphone brands
brands = ['Brand A', 'Brand B', 'Brand C', 'Brand D', 'Brand E']
market_share = [30, 25, 20, 15, 10]
# Create a pie chart
plt.figure(figsize=(8, 8))
plt.pie(market_share, labels=brands, autopct='%1.1f%%', startangle=140, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99','#c2c2f0'])
# Highlight the brand with maximum market share
max_index = market_share.index(max(market_share))
plt.pie([market_share[max_index]], labels=[brands[max_index]], autopct='%1.1f%%', startangle=140, colors=['#ff9999'], explode=[0.1])
# Add title
plt.title('Market Share of Smartphone Brands')
# Display the chart
plt.show()
'''Output:
A pie chart will be displayed showing the market share of different smartphone brands, with the brand having the maximum market share highlighted.
'''
