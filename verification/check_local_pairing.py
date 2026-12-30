"""Check the paired score on a mixed marginal and the rank bound. Uses NumPy."""
from itertools import combinations
import numpy as np


def modes_and_scores():
    # Order a_i, a_j, b_i, b_j. Build a full Fock density by exterior powers.
    sets = [x for k in range(5) for x in combinations(range(4), k)]
    c = np.zeros((4, 16, 16))
    for j, x in enumerate(sets):
        for r, k in enumerate(x):
            c[k, sets.index(x[:r]+x[r+1:]), j] = (-1)**r
    p = c[1] @ c[0]
    q = c[3] @ c[2]
    score = (p + p.T) @ ((q.T - q) / 1j)
    return sets, score


def check_score():
    sets, score = modes_and_scores()
    for x, y in ((.41, .33), (.27, .03), (.45, .44)):
        for theta in (-.3, 0., .7, np.pi):
            C = np.eye(4, dtype=complex)/2
            C[:2, 2:] = np.exp(1j*theta)*np.diag([x, y])
            C[2:, :2] = C[:2, 2:].conj().T
            D = C @ np.linalg.inv(np.eye(4)-C)
            rho = np.zeros((16, 16), complex)
            for i, a in enumerate(sets):
                for j, b in enumerate(sets):
                    if len(a) == len(b):
                        rho[i, j] = np.linalg.det(D[np.ix_(a, b)])
            rho /= np.trace(rho)
            mean = np.trace(rho @ score)
            second = np.trace(rho @ score @ score)
            np.testing.assert_allclose(mean, 2*x*y*np.sin(2*theta), atol=1e-11)
            np.testing.assert_allclose(second, (1+16*x*x*y*y)/4, atol=1e-11)
    print("four-mode mixed-state moments verified")


def check_weights():
    for L, R in ((64, 1), (95, 4), (191, 11), (512, 4)):
        a, b = np.arange(L), R+1+np.arange(L)
        d = b[:, None]+a
        K = np.sin(np.pi*(d % 4)/2)/(np.pi*d)
        W = np.sum(K**2)
        parts = [K[np.ix_(b % 2 == r, a % 2 != r)] for r in (0, 1)]
        chosen = max(parts, key=np.linalg.norm)
        s = np.linalg.svd(chosen, compute_uv=False)
        J = 1+int(np.log2((R+L)/(R+1)))
        assert np.sum(s[:2*J]**2) >= 4*W/9 - 1e-12
        products = s[:2*J:2]*s[1:2*J:2]
        slope = 4*products.sum()
        variance = np.sum((1+16*products**2)/4)
        assert slope >= 8*W/9-.5-1e-12 and variance <= J
        print(L, R, "pairs", J, "slope", slope, "variance", variance,
              "information lower bound", slope**2/variance)


if __name__ == "__main__":
    check_score()
    check_weights()
