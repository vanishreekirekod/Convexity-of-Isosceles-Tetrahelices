import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['mathtext.fontset'] = 'stix'

def lab(ax, x, y, s, fs=12):
    ax.text(x, y, s, ha='center', va='center', fontsize=fs)

x = np.linspace(0, 2.5, 400)
y = np.linspace(0, 2.5, 400)
X, Y = np.meshgrid(x, y)


#Z2 = 3*X**4 + (2*Y**2 - 6)*X**2 - 5*Y**4 + 2*Y**2 + 3

Z1  = 3*X**4 + (-6*Y**2 + 2)*X**2 + 3*Y**4 + 2*Y**2 - 5      # L_purple, branch 1: 3*gamma = pi   (gamma = 60 deg)
Z1b = X**4 + (-2*Y**2 + 6)*X**2 + Y**4 + 6*Y**2 - 7          # L_purple, branch 2: 3*gamma = 2*pi (gamma = 120 deg)
Z2  = 5*X**4 + (-2*Y**2 - 2)*X**2 - 3*Y**4 + 6*Y**2 - 3      # L_red,    branch 1: 3*alpha = pi   (alpha = 60 deg)
Z2b = 7*X**4 + (-6*Y**2 - 6)*X**2 - Y**4 + 2*Y**2 - 1        # L_red,    branch 2: 3*alpha = 2*pi (alpha = 120 deg)
Z3 = X**4+(-2*Y**2+2)*X**2+Y**4+2*Y**2-3                     # L_blue:  2*gamma = pi
Z4 = X**4+(2*Y**2-2)*X**2-3*Y**4+2*Y**2+1                    # L_black: 2*beta  = pi
Z5 = 3*X**4+(-2*Y**2-2)*X**2-Y**4+2*Y**2-1                   # L_olive: 2*alpha = pi


fig, ax = plt.subplots()

# Quartic curves
contour1  = ax.contour(X, Y, Z1,  levels=[0], colors='purple')
contour1b = ax.contour(X, Y, Z1b, levels=[0], colors='purple')   # second branch of L_purple
contour2  = ax.contour(X, Y, Z2,  levels=[0], colors='red')
contour2b = ax.contour(X, Y, Z2b, levels=[0], colors='red')      # second branch of L_red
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
h1, _ = contour1.legend_elements()
h2, _ = contour2.legend_elements()
h3, _ = contour3.legend_elements()
h4, _ = contour4.legend_elements()
h5, _ = contour5.legend_elements()
h6, _ = contour6.legend_elements()
h7, _ = contour7.legend_elements()
h8, _ = contour8.legend_elements()

handles = [h2[0], h1[0], h5[0], h4[0], h3[0], line1, line2, line3, h6[0], h7[0], h8[0]]
labels = [
    r'$\mathcal{L}_{red}$',
    r'$\mathcal{L}_{purple}$',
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
lab(ax, 0.95, 1.25, r'$\mathbf{s}_{1}$')
lab(ax, 1.28, 1.41, r'$\mathbf{s}_{2}$')
lab(ax, 1.17, 1.15, r'$\mathbf{s}_{3}$')
lab(ax, 1.23, 0.98, r'$\mathbf{s}_{4}$')            # moved: between olive and red branch 2
lab(ax, 1.06, 0.67, r'$\mathbf{s}_{5}$')
lab(ax, 0.93, 0.67, r'$\mathbf{s}_{6}$')
lab(ax, 0.78, 0.83, r'$\mathbf{s}_{7}$')            # moved: between purple branch 2 and red
lab(ax, 0.80, 0.99, r'$\mathbf{s}_{8}$')
lab(ax, 0.69, 1.07, r'$\mathbf{s}_{9}$')
lab(ax, 0.99, 0.95, r'$\mathbf{s}_{10}$')
lab(ax, 1.58, 1.30, r'$\mathbf{s}_{11}$')            # was s_4'
lab(ax, 0.66, 0.80, r'$\mathbf{s}_{12}$')            # was s_7'
lab(ax, 0.72, 1.45, r'$\mathcal{N}$')
lab(ax, 0.56, 0.63, r'$\mathcal{N}$')
lab(ax, 1.52, 0.84, r'$\mathcal{N}$')

plt.tight_layout()  # Adjust layout to make room for the legend
plt.savefig("dihed2n.png", dpi=300, bbox_inches='tight')
plt.show()
