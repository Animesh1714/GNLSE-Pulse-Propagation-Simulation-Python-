import sys
import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline
from figure import plot_propagation_dynamics  # Assuming plot function is imported from a custom module
from GNLStools import GNLS, noise_model_01, noise_model_02, noise_model_03

# Set computational grid parameters as in Code A
z, dz = np.linspace(0, 7.5e3, 10000, retstep=True)           # (micron)
t = np.linspace(-2500, 2500, 2**14, endpoint=False)         # (fs)
w = np.fft.fftfreq(t.size, d=t[1]-t[0])*2*np.pi

# Load raw data for dispersion properties using snippet C
try:
    file_path =  r"D:\Seafile\My Library\Master's thesis\input files\beta2_diamond_raw.dat"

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
        beta1_wOpt_fun = cubic_spline.derivative(nu=1)
        beta2_wOpt_fun = cubic_spline.derivative(nu=2)

        # Define the dispersion profile function
        def D_w_fun(w, w0):
            return cubic_spline(w + w0) - cubic_spline(w0) - beta1_wOpt_fun(w0) * w

        # Nonlinear coefficient
        gamma = 9.6e-6  # (1/W/micron)

        # Specify initial pulse parameters as in Code A
        w0 = 1.82  # (rad/fs) optical frequency of pump pulse
        N = 7.                      # soliton order
        t0 = 20.                    # (fs) duration of input pulse

        # Initial condition without noise
        u0 = N * np.sqrt(np.abs(beta2_wOpt_fun(w0)) / gamma / t0 / t0)
        ut = u0 / np.cosh(t / t0)

        # Instantiate GNLS model as in Code A
        gnls = GNLS(
            w,               # (rad/fs)
            beta_n=[-1.],    # will be overwritten using spline model
            gamma=gamma,     # (1/W/micron)
            w0=w0,           # (rad/fs)
            fR=0.20,         # (-)
            tau1=4.0,        # (fs)
            tau2=5.7         # (fs)
        )

        # Overwrite propagation constant using spline model
        gnls.beta_w1 = D_w_fun(w, w0)

        # RK4IP pulse propagation as in Code A
        uw = np.fft.ifft(ut)
        res_uw = [uw]
        res_z = [0]
        P = np.exp(gnls.Lw * dz / 2)
        for n in range(1, z.size):
            uw_I = P * uw
            k1 = P * gnls.Nw(uw) * dz
            k2 = gnls.Nw(uw_I + k1 / 2) * dz
            k3 = gnls.Nw(uw_I + k2 / 2) * dz
            k4 = gnls.Nw(P * uw_I + k3) * dz
            uw = P * (uw_I + k1 / 6 + k2 / 3 + k3 / 3) + k4 / 6
            if n % 20 == 0:
                res_uw.append(uw)
                res_z.append(z[n])

        # Generate figure as in Code A
        plot_propagation_dynamics(np.asarray(res_z), t, w, np.asarray(res_uw))

except FileNotFoundError:
    print("File not found.")
    sys.exit(1)
except IOError:
    print("An error occurred while reading the file.")
    sys.exit(1)
