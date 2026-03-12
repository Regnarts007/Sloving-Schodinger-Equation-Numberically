import solve
import numpy as np
import matplotlib.pyplot as plt
from transmon import V, pngname

# arguements setting
Tcoef = 0.1
begin = -3
end = 3
step = 0.02
n = 5

# plot initialization
plt.figure(figsize=(6,10))
plt.xlabel("x")
plt.ylabel("E")
# plt.ylim(0, 2.5)
solve.drawV(V, begin, end)

# solve for the solution
xlist, H = solve.getH(V, Tcoef, begin, end, step)
E, psi = solve.solve_and_draw(xlist, H, n, label="transmon solution")

# add En as y ticks
plt.yticks(E[:n])
# default_ticks = plt.yticks()[0]
# all_ticks = np.unique(np.concatenate((default_ticks, E[:n])))
# plt.yticks(all_ticks)

# a harmonic potential use to compare
def sr(x):
    return x * x / 2

solve.drawV(sr, begin, end, color="gray", linestyle="--")
xlist, H_sr = solve.getH(sr, Tcoef, begin, end, 0.1)
E_sr, psi_sr = solve.solve_and_draw(xlist, H_sr, n, label="harmonic solution", color="g", linestyle="--")

# delete the repeated labels
lines, labels = plt.gca().get_legend_handles_labels()
new_labels = dict(zip(labels, lines))
plt.legend(new_labels.values(), new_labels.keys(), loc="upper center")

# output
# print(E_sr)
print(new_labels)
plt.savefig(pngname)
plt.show()
