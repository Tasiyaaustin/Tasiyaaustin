"""Independent synthetic example of a continuous transportation LP."""
import numpy as np
from scipy.optimize import linprog

# Invented demonstration inputs; not the course case data.
price = np.array([120., 125., 130.])
cost = np.array([85., 70., 78.])
freight = np.array([[5., 12., 15.], [10., 6., 9.], [8., 11., 4.]])
capacity = np.array([100., 160., 100.])
minimum = np.array([80., 0., 0.])
demand_min = np.array([40., 50., 30.])
demand_max = np.array([80., 90., 70.])
n, m = freight.shape
S = np.kron(np.eye(n), np.ones((1, m)))
D = np.tile(np.eye(m), (1, n))
objective = (cost[:, None] + freight - price).ravel()


def solve(enforce_moq):
    lower = minimum if enforce_moq else np.zeros(n)
    bounds = [(0, None)] * (n * m)
    if enforce_moq:
        bounds[0] = (40, None)  # example lane commitment
    result = linprog(objective, A_ub=np.vstack([S, -S, D, -D]),
                     b_ub=np.r_[capacity, -lower, demand_max, -demand_min],
                     bounds=bounds, method='highs')
    if not result.success:
        raise RuntimeError(result.message)
    x = result.x.reshape(n, m)
    assert np.all(x.sum(axis=1) <= capacity + 1e-7)
    assert np.all(x.sum(axis=1) >= lower - 1e-7)
    assert np.all(x.sum(axis=0) <= demand_max + 1e-7)
    assert np.all(x.sum(axis=0) >= demand_min - 1e-7)
    assert not enforce_moq or x[0, 0] >= 40 - 1e-7
    print('With commitments' if enforce_moq else 'Without commitments')
    print(x)
    print(f'Profit: {-result.fun:.2f}')
    print('Capacity marginal profit per additional ton:', -result.ineqlin.marginals[:n])
    return -result.fun


if __name__ == '__main__':
    baseline, relaxed = solve(True), solve(False)
    print(f'Profit uplift: {(relaxed / baseline - 1):.2%}')
