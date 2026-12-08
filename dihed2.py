import numpy as np
import matplotlib.pyplot as plt
import warnings
from matplotlib import MatplotlibDeprecationWarning
warnings.filterwarnings("ignore", category=MatplotlibDeprecationWarning)

plt.rcParams['mathtext.fontset'] = 'stix'

def lab(ax, x, y, s, fs=12):
    ax.text(x, y, s, ha='center', va='center', fontsize=fs)

x = np.linspace(0, 2.5, 400)
y = np.linspace(0, 2.5, 400)
X, Y = np.meshgrid(x, y)


Z3 = X**4+(-2*Y**2+2)*X**2+Y**4+2*Y**2-3                     # L_blue:  2*gamma = pi
Z4 = X**4+(2*Y**2-2)*X**2-3*Y**4+2*Y**2+1                    # L_black: 2*beta  = pi
Z5 = 3*X**4+(-2*Y**2-2)*X**2-Y**4+2*Y**2-1                   # L_olive: 2*alpha = pi


fig, ax = plt.subplots()

# Quartic curves
contour3 = ax.contour(X, Y, Z3, levels=[0], colors='blue')
contour4 = ax.contour(X, Y, Z4, levels=[0], colors='black')
contour5 = ax.contour(X, Y, Z5, levels=[0], colors='olive')


# Linear equations (all orange)
line1, = ax.plot(x, 1-x, color='orange', linestyle='--', label='x+y=1')
line2, = ax.plot(x, x-1, color='orange', linestyle='-.', label='x-y=1')
line3, = ax.plot(x, x+1, color='orange', linestyle=':', label='y-x=1')

# Quadratic curves
contour6 = ax.contour(X, Y, X**2 + Y**2 - 1, levels=[0], colors='green', linestyles='dashed')
contour7 = ax.contour(X, Y, X**2 - Y**2 - 1, levels=[0], colors='green', linestyles='dotted')
contour8 = ax.contour(X, Y, Y**2 - X**2 - 1, levels=[0], colors='green', linestyles='dashdot')


# --- Legend handles ---
h3, _ = contour3.legend_elements()
h4, _ = contour4.legend_elements()
h5, _ = contour5.legend_elements()
h6, _ = contour6.legend_elements()
h7, _ = contour7.legend_elements()
h8, _ = contour8.legend_elements()

handles = [h5[0], h4[0], h3[0], line1, line2, line3, h6[0], h7[0], h8[0]]
labels = [
    r'$\mathcal{L}_{olive}$',
    r'$\mathcal{L}_{black}$',
    r'$\mathcal{L}_{blue}$',
    r'$a+b-1$',
    r'$a-b-1$',
    r'$b-a-1$',
    r'$a²+b²-1$',
    r'$a²-b²-1$',
    r'$b²-a²-1$'
]

ax.set_xlim(0, 2.2)
ax.set_ylim(0, 2.2)
ax.set_xlabel('a')
ax.set_ylabel('b')

#ax.plot(0.85, 1.12, marker='.', color='red', markersize=8)   # test point

# Place the legend outside the plot
ax.legend(handles, labels, loc='center left', bbox_to_anchor=(1.04, 0.5), fontsize='small', borderaxespad=0)

# --- Stratum labels ---
lab(ax, 0.92, 1.18, r'$\mathbf{s}_{1}$')
lab(ax, 0.96, 1.00, r'$\mathbf{s}_{2}$')
lab(ax, 1.26, 0.93, r'$\mathbf{s}_{3}$')
lab(ax, 0.79, 0.78, r'$\mathbf{s}_{4}$')
lab(ax, 0.73, 1.44, r'$\mathcal{N}$')
lab(ax, 0.55, 0.62, r'$\mathcal{N}$')
lab(ax, 1.46, 0.72, r'$\mathcal{N}$')

plt.tight_layout()  # Adjust layout to make room for the legend
plt.savefig("dihed2.png", dpi=300, bbox_inches='tight')
plt.show()
