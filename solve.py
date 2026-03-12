import numpy as np
import matplotlib.pyplot as plt

def drawV(V, begin, end, *args, **kwargs):
    x = np.arange(begin, end+0.1, 0.1)
    plt.plot(x, [V(i) for i in x], *args, **kwargs)

def getH(V, Tcoef, begin, end, step = 0.1):
    # array of discrete x cordinates
    xlist = np.arange(begin, end + step, step)
    dim = len(xlist)

    # T = -Tcoef * d^2/dx^2
    H = -Tcoef * (np.eye(dim, dim, 1) +
                  np.eye(dim, dim, -1) -
                  np.eye(dim, dim) * 2) / (step ** 2)

    # H = T + V
    for i in range(dim):
        H[i][i] += V(xlist[i])

    return xlist, H

def solve_and_draw(xlist, H, n = 5, *args, **kwargs):
    # solve
    E, psi = np.linalg.eig(H)

    # num of drawn eigenstates
    dim = len(xlist)
    num = min(dim, n)

    # normalization
    step = xlist[1] - xlist[0]
    Tcoef = -H[0, 1] * step * step
    norm = Tcoef * np.sqrt(1 / step)

    # draw
    defaults = {
        "color" : "r",
        "linestyle" : "-"
    }
    plot_kwargs = {**defaults, **kwargs}
    for i in range(num):
        sign = 1
        if psi[0, i] < 0:
            sign = -1
        plt.plot(xlist, sign * norm * psi[:, i] + E[i] * np.ones(dim),
                 *args, **plot_kwargs)

    return E, psi

