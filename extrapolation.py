# -*- coding: utf-8 -*-
"""
Created on Tue Aug 20 15:17:36 2024

@author: anime
"""
import numpy as np
from scipy.interpolate import interp1d
import matplotlib.pyplot as plt



# Load the data from the .dat file
# Assuming the file has two columns: x and y, separated by whitespace
file_path = r"D:\Seafile\My Library\Master's thesis\input files\beta2_diamond_raw.dat"
data = np.loadtxt(file_path)

# Split into x and y components
x = data[:, 0]  # First column as x-values
y = data[:, 1]  # Second column as y-values




# Create an interpolation function with extrapolation enabled
f = interp1d(x, y, fill_value="extrapolate")

# Define the new x-values to extrapolate to 10,000 points
x_new = np.linspace(x.min(), x.max() + (x.max() - x.min()) / (len(x)-1) * (10000 - len(x)), 10000)

# Calculate the new y-values using the interpolation function
y_new = f(x_new)




# Combine x_new and y_new into a single array
new_data = np.column_stack((x_new, y_new))

# Save the new data to a .dat file
np.savetxt('extrapolated_data.dat', new_data, fmt='%.6f')
plt.plot(x, y, label='Original Data')
plt.plot(x_new, y_new, label='Extrapolated Data', linestyle='--')
plt.legend()
plt.show()