import numpy as np
import matplotlib.pyplot as plt

# Constants and Parameters
c = 3e8  # Speed of light in vacuum (m/s)
lambda_0 = 647e-9  # Center wavelength (m)
omega_0 = 2 * np.pi * c / lambda_0  # Central angular frequency (rad/s)
P0 = np.log(400)  # Peak power (W)
T_R = 3e-15  # Relaxation time (s)
Omega_R = 1 / T_R  # Characteristic Raman frequency shift (1/T_R)
z_max = 1  # Fiber length (m)
beta2 = -1e-27  # Dispersion coefficient (s^2/m)
beta3 = 0.05e-39  # Third-order dispersion coefficient (s^3/m)
beta4 = 5e-56  # Fourth-order dispersion coefficient (s^4/m)
gamma = 150e-3  # Nonlinear coefficient (m^-1/W)
alpha = 0.2e-3  # Fiber attenuation (dB/m)
t_max = 10e-12  # Time window (10 ps)
t_points = 2**12  # Number of points in time grid

dt = t_max / t_points  # Time step
t = np.linspace(-t_max / 2, t_max / 2, t_points)  # Time grid
df = 1 / t_max  # Frequency step
frequencies = np.fft.fftfreq(t_points, dt)  # Frequency grid
frequencies = np.fft.fftshift(frequencies)  # Shift to center at zero frequency


# Frequency detuning grid (Omega = omega - omega_0)
Omega = frequencies  # Frequency detuning range (in Hz)

# Convert to appropriate units for dispersion coefficients (convert ps to s and km to m)
beta2 = beta2 * 1e-12 / 1e-3  # in s/m
beta3 = beta3 * 1e-18 / 1e-3  # in s^2/m
beta4 = beta4 * 1e-24 / 1e-3  # in s^3/m

# Define the Raman response in frequency domain
def raman_response(Omega, Omega_R):
    return (Omega_R**2) / (Omega_R**2 + Omega**2)

# Define the phase mismatch terms (Delta k_o and Delta k_e)
def delta_k_o(Omega, beta3, beta5):
    return (beta3 * Omega**3) / 3

def delta_k_e(Omega, beta2, beta4):
    return beta2 * Omega**2 / 2 + beta4 * Omega**4 / 24

# Calculate the modulation instability gain (g(Omega)) using the formula
def MI_gain(Omega, gamma, P0, raman_response, delta_k_o, delta_k_e):
    # Raman response at frequency Omega
    R_Omega = raman_response(Omega, Omega_R)
    
    # Phase mismatch terms
    dko = delta_k_o(Omega, beta3, beta5=0)  # Odd-order mismatch (since we are ignoring higher orders for simplicity)
    dke = delta_k_e(Omega, beta2, beta4)  # Even-order mismatch
    
    # Nonlinear term: 2 * gamma * P0 * R(Omega)
    nonlinear_term = 2 * gamma * P0 * R_Omega
    
    # MI gain formula (modulation instability gain)
    gain = np.imag(np.sqrt((dke + nonlinear_term) * dke + 0j))
    
    return gain

# Calculate the MI gain spectrum
gain_spectrum = MI_gain(Omega, gamma, P0, raman_response, delta_k_o, delta_k_e)

# Plot the gain spectrum
plt.figure(figsize=(8, 6))
plt.plot(Omega / 1e12, gain_spectrum)  # Omega in THz for plotting
plt.title('Modulation Instability Gain Spectrum')
plt.xlabel('Frequency Detuning (THz)')
plt.ylabel('Gain (arbitrary units)')
plt.grid(True)
plt.show()
