import numpy as np
from scipy.interpolate import CubicSpline
import matplotlib.pyplot as plt

def plot_data_analysis(file_path):
    try:
        # Initialize lists to store the segregated columns
        x = []
        y = []

        # Open and read the file line by line
        with open(file_path, 'r') as f:
            for line in f:
                # Skip empty or comment lines
                if line.strip() == '' or line.startswith('#'):
                    continue

                # Split each line into columns
                columns = line.split()

                # Assuming two numeric columns
                if len(columns) >= 2:
                    x_val = float(columns[0])
                    y_val = float(columns[1])

                    if 0.7 <= x_val <= 8:
                        x.append(x_val)
                        y.append(y_val)

        # Convert to NumPy arrays
        x = np.array(x)
        y = np.array(y)

        # Polynomial fitting
        coefficients_6 = np.polyfit(x, y, deg=6)
        coefficients_9 = np.polyfit(x, y, deg=9)

        # Residue
        poly_9_interp = np.poly1d(coefficients_9)(x)
        residue_9 = y - poly_9_interp

        # Cubic spline
        cubic_spline = CubicSpline(x, y)
        x_finer = np.linspace(min(x), max(x), 1000)
        poly_6_interp = np.poly1d(coefficients_6)(x_finer)
        poly_9_interp = np.poly1d(coefficients_9)(x_finer)
        y_spline_interp = cubic_spline(x_finer)

        # Plotting
        plt.figure(figsize=(7, 4.67))
        plt.scatter(x[::30], y[::30], color='black', label='Data Points', s=5, zorder=0)
        plt.plot(x_finer, poly_6_interp, "red", dashes=[1, 1], label='Degree 6 Polynomial Fit', linewidth=1.2)
        plt.plot(x_finer, poly_9_interp, "red", dashes=[3, 2], label='Degree 9 Polynomial Fit', linewidth=1.2)
        plt.plot(x_finer, y_spline_interp, "blue", label='Cubic Spline Interpolation', linewidth=1)

        plt.xlabel(r'Angular frequency $\omega$ (rad/fs)')
        plt.ylabel(r'GVD $\beta_2(\omega)$ (ps$^2$/m)')
        plt.legend()

        # Inset plot
        ax_inset = plt.axes([0.23, 0.6, 0.3, 0.2])
        ax_inset.scatter(x[::15], residue_9[::15], color='red', s=0.1)
        ax_inset.set_title('Residue of Degree 9 Polynomial Fit', fontsize=8)
        ax_inset.axhline(0, color='black', linestyle='--', linewidth=0.6)

        plt.savefig('plot4.png', format='png', dpi=300)
        plt.show()

    except FileNotFoundError:
        print("File not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Call the function
file_path_1 = r"D:\Seafile\My Library\Master's thesis\input files\beta2_diamond_raw.dat"
plot_data_analysis(file_path_1)
