# -*- coding: utf-8 -*-
"""
Created on Sat Jun 15 15:30:53 2024

@author: anime
"""
import numpy as np
from scipy.interpolate import CubicSpline

def beta_w_gen(file_path, w0):
    try:
        with open(file_path, 'r') as file:
            # Initialize lists to store the segregated columns
            x = []
            y = []

            # Read the file line by line
            for line in file:
                # Split each line into columns based on the space delimiter
                columns = line.split()

                # Assuming there are at least two columns in each line
                if len(columns) >= 2:
                    x_val = float(columns[0])  # First column converted to float
                    y_val = float(columns[1])  # Second column converted to float

                    # Restrict data to the range x=0.7 to x=8
                    if 0.7 <= x_val <= 8:
                        x.append(x_val)
                        y.append(y_val)

            # Convert lists x and y into numpy arrays
            x = np.array(x)
            y = np.array(y)
            cubic_spline = CubicSpline(x, y)

            # Define lambda functions for derivatives
            y_spline_interp_diff1 = cubic_spline.derivative(nu=1)
            y_spline_interp_diff2 = cubic_spline.derivative(nu=2)
            
            # Define the beta_w function
            beta_w = cubic_spline(w + w0) - cubic_spline(w0) - y_spline_interp_diff1(w0) * w

            return beta_w
    except FileNotFoundError:
        print("File not found.")
    except IOError:
        print("An error occurred while reading the file.")
        return None

# Example usage
file_path = r"D:\Seafile\My Library\Master's thesis\input files\beta2_diamond_raw.dat"
beta_w_function = beta_w_gen(file_path, 2.2559)
if beta_w_function:
    print(beta_w_function)  # Outputs the lambda function reference

#     # Example of using the returned lambda function
#     w = 1
#     w0 = 2.2559
#     result = beta_w_function(w, w0)
#     print(f"Result for w={w}, w0={w0}: {result}")
