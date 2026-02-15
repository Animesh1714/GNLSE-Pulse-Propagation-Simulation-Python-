import numpy as np
from scipy.interpolate import CubicSpline
import matplotlib.pyplot as plt

def plot_data_analysis(file_path):
    try:
            file_path_1 = np.load(file_path, allow_pickle=True)
            # Initialize lists to store the segregated columns
            x = file_path_1['w']              # angular (optical) frequency of raw data
            y = file_path_1['beta']          # raw propagation constant

            # Read the file line by line
            for line in file_path_1:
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

            # Perform polynomial fitting with degree 6
            coefficients_6 = np.polyfit(x, y, deg=6)

            # Perform polynomial fitting with degree 9
            coefficients_9 = np.polyfit(x, y, deg=9)

            # Calculate residues for degree 9 polynomial fit
            poly_9_interp = np.poly1d(coefficients_9)(x)
            residue_9 = y - poly_9_interp

            # Perform cubic spline interpolation
            cubic_spline = CubicSpline(x, y)

            # Generate a finer x grid for plotting
            x_finer = np.linspace(min(x), max(x), 1000)

            # Evaluate the polynomial functions at the finer x grid
            poly_6_interp = np.poly1d(coefficients_6)(x_finer)
            poly_9_interp = np.poly1d(coefficients_9)(x_finer)
            y_spline_interp = cubic_spline(x_finer)

            # Set the aspect ratio of the plot
            plt.figure(figsize=(7, 4.67))  # Approximately 50% of A4 sheet size

            # Plot the original data points
            plt.scatter(x[::30], y[::30], color='black', label=r'Data Points', s=5, zorder=0)

            # Plot the polynomial fittings
            plt.plot(x_finer, poly_6_interp, "red", dashes=[1, 1], label=r'Degree 6 Polynomial Fit', linewidth=1.2,
                     zorder=1)
            plt.plot(x_finer, poly_9_interp, "red", dashes=[3, 2], label=r'Degree 9 Polynomial Fit', linewidth=1.2,
                     zorder=2)

            # Plot the cubic spline interpolation
            plt.plot(x_finer, y_spline_interp, "blue", label=r'Cubic Spline Interpolation', linewidth=1, zorder=3)

            plt.xlabel(r'Angular frequency $\omega$ (rad/fs)')
            plt.ylabel(r'GVD $\beta_2(\omega)$ (ps$^2$/m)')
            plt.legend()

            # Create inset plot for residue of degree 9 polynomial fit
            ax_inset = plt.axes([0.23, 0.6, 0.3, 0.2])  # [left, bottom, width, height]
            ax_inset.scatter(x[::15], residue_9[::15], color='red', s=0.1)
            ax_inset.set_title('Residue of Degree 9 Polynomial Fit', fontsize=8)
            ax_inset.axhline(0, color='black', linestyle='--', linewidth=0.6, zorder=0)

            plt.savefig('plot4.png', format = 'png', dpi=300)
            plt.show()

    except FileNotFoundError:
        print("File not found.")
    except IOError:
        print("An error occurred while reading the file.")


file_path_1 = r"D:\Seafile\My Library\Master's thesis\input files\beta2_diamond_raw.dat"
plot_data_analysis(file_path_1)
