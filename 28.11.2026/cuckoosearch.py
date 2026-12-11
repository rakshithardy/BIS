
import numpy as np
from scipy.special import gamma

def objective_function(x):
    return np.sum(x**2)


def get_levy_step(beta, dim):
    num = gamma(1 + beta) * np.sin(np.pi * beta / 2)
    den = gamma((1 + beta) / 2) * beta * (2 ** ((beta - 1) / 2))
    sigma_u = (num / den) ** (1 / beta)

    u = np.random.normal(0, sigma_u, size=dim)
    v = np.random.normal(0, 1, size=dim)

    step = u / (np.abs(v) ** (1 / beta))
    return step


def cuckoo_search(obj_func, lb, ub, dim, n_nests=25, max_iter=1000, pa=0.25, beta=1.5):
    lb = np.full(dim, lb) if np.isscalar(lb) else np.array(lb)
    ub = np.full(dim, ub) if np.isscalar(ub) else np.array(ub)

    nests = np.random.uniform(lb, ub, (n_nests, dim))
    fitness = np.array([obj_func(nest) for nest in nests])

    best_idx = np.argmin(fitness)
    best_nest = nests[best_idx].copy()
    best_fitness = fitness[best_idx]

    for _ in range(max_iter):
        for i in range(n_nests):
            step_size = 0.01 * get_levy_step(beta, dim) * (nests[i] - best_nest)
            new_nest = nests[i] + step_size * np.random.randn(dim)
            new_nest = np.clip(new_nest, lb, ub)

            new_fitness = obj_func(new_nest)
            j = np.random.randint(0, n_nests)

            if new_fitness < fitness[j]:
                nests[j] = new_nest
                fitness[j] = new_fitness

        abandon = np.random.rand(n_nests, dim) < pa

        steps = np.random.rand() * (
            nests[np.random.permutation(n_nests)] -
            nests[np.random.permutation(n_nests)]
        )

        new_nests = nests + steps * abandon

        for i in range(n_nests):
            new_nests[i] = np.clip(new_nests[i], lb, ub)
            new_fitness = obj_func(new_nests[i])

            if new_fitness < fitness[i]:
                nests[i] = new_nests[i]
                fitness[i] = new_fitness

        current_best_idx = np.argmin(fitness)

        if fitness[current_best_idx] < best_fitness:
            best_fitness = fitness[current_best_idx]
            best_nest = nests[current_best_idx].copy()

    return best_nest, best_fitness


if __name__ == "__main__":
    best_solution, min_value = cuckoo_search(
        obj_func=objective_function,
        lb=-5.0,
        ub=5.0,
        dim=10,
        n_nests=25,
        max_iter=1000,
        pa=0.25
    )
    print("Somagutta Rakshitha Reddy _1BF24CS296")
    print("Best Solution:", best_solution)
    print("Minimum Value:", min_value)
