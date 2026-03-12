import matplotlib
import matplotlib.pyplot as plt

import matplotlib.pyplot as plt
# Data
categories = ['A', 'B', 'C', 'D']
values = [10, 15, 7, 12]

# Create the bar plot
plt.bar(categories, values)

# Add labels and a title for clarity
plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Simple Bar Plot')

# Display the plot in the Replit output window
plt.savefig('my_figure.png')