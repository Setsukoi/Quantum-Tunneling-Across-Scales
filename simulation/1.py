import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    'font.family': 'serif',
    'font.serif':  ['Times New Roman'],
    'mathtext.fontset': 'stix',
})

def barrier_height(i):
    return 2 * (np.sqrt(1 - i**2) - i * np.arccos(i))

def omega_p(i):
    return (1 - i**2) ** 0.25

i_vals = np.linspace(0.30, 0.97, 200)
T_vals = np.linspace(0.005, 0.38, 200)
I, T   = np.meshgrid(i_vals, T_vals)

dU  = barrier_height(I)
c   = omega_p(I) / (2 * np.pi)
Gth = c * np.exp(-dU / T)
Gq  = c * np.exp(-7.2 * dU / omega_p(I))
P   = 1 - np.exp(-(Gth + Gq) * 100)

fig, ax = plt.subplots(figsize=(8, 5), dpi=100)
cf = ax.contourf(I, T, P, levels=30, cmap='coolwarm')
plt.colorbar(cf, ax=ax, label=r'Escape Probability $P$')

ax.contour(I, T, P, levels=[0.5], colors='black', linewidths=2)
ax.annotate(r'$P = 0.5$', xy=(0.52, 0.20), xytext=(0.44, 0.20),
            color='black', fontsize=9,
            arrowprops=dict(arrowstyle='->', color='black'))

ax.plot(i_vals, omega_p(i_vals) / 7.2, color='white', linestyle='--', linewidth=2)
ax.text(0.8, 0.12, r'$T^* = \hbar\omega_p/7.2\,k_B$', color='white', fontsize=12)


ax.text(0.39, 0.05, 'Trapped\n$V = 0$',
        color='white', fontsize=15, ha='center', fontweight='bold')
ax.text(0.8, 0.26, 'Resistive\n$V \\neq 0$',
        color='white', fontsize=15, ha='center', fontweight='bold')

ax.set_xlabel(r'Normalized Bias Current $i = I/I_c$')
ax.set_ylabel(r'Temperature $T$')
plt.tight_layout()
plt.savefig('phase_diagram.pdf')
plt.show()