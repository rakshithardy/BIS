
import numpy as np


class GreyWolfOptimizerTracker:

    def __init__(self, fitness_function, num_wolves=10, dimensions=2,
                 max_iter=10, lb=-50, ub=50):

        self.fitness_func = fitness_function
        self.num_wolves = num_wolves
        self.dimensions = dimensions
        self.max_iter = max_iter
        self.lb = lb
        self.ub = ub

        self.positions = np.random.uniform(
            self.lb, self.ub, (self.num_wolves, self.dimensions)
        )

        self.alpha_pos = np.zeros(self.dimensions)
        self.alpha_score = float('inf')

        self.beta_pos = np.zeros(self.dimensions)
        self.beta_score = float('inf')

        self.delta_pos = np.zeros(self.dimensions)
        self.delta_score = float('inf')

    def hunt(self):

        self._update_leaderboard()

        for t in range(self.max_iter):

            a = 2.0 - t * (2.0 / self.max_iter)

            for i in range(self.num_wolves):

                new_position = np.zeros(self.dimensions)

                for d in range(self.dimensions):

                    r1, r2 = np.random.rand(), np.random.rand()
                    A1 = 2 * a * r1 - a
                    C1 = 2 * r2
                    D_alpha = abs(C1 * self.alpha_pos[d] - self.positions[i, d])
                    X1 = self.alpha_pos[d] - A1 * D_alpha

                    r1, r2 = np.random.rand(), np.random.rand()
                    A2 = 2 * a * r1 - a
                    C2 = 2 * r2
                    D_beta = abs(C2 * self.beta_pos[d] - self.positions[i, d])
                    X2 = self.beta_pos[d] - A2 * D_beta

                    r1, r2 = np.random.rand(), np.random.rand()
                    A3 = 2 * a * r1 - a
                    C3 = 2 * r2
                    D_delta = abs(C3 * self.delta_pos[d] - self.positions[i, d])
                    X3 = self.delta_pos[d] - A3 * D_delta

                    new_position[d] = (X1 + X2 + X3) / 3.0

                self.positions[i] = new_position

            self._update_leaderboard()

            print(f"=== END OF ITERATION {t + 1} ===")
            print(f"Alpha Status -> Position: {np.round(self.alpha_pos, 4)} | Score: {self.alpha_score:.6f}")
            print(f"Beta Status -> Position: {np.round(self.beta_pos, 4)} | Score: {self.beta_score:.6f}")
            print(f"Delta Status -> Position: {np.round(self.delta_pos, 4)} | Score: {self.delta_score:.6f}")
            print("-" * 60)

        print("\n" + "=" * 25 + " FINAL RESULTS " + "=" * 25)
        print(f"Ultimate Alpha Coordinates Found: {np.round(self.alpha_pos, 4)}")
        print(f"Final Minimum Target Score Reached: {self.alpha_score:.6f}")
        print("=" * 65)

    def _update_leaderboard(self):

        for i in range(self.num_wolves):

            self.positions[i] = np.clip(
                self.positions[i], self.lb, self.ub
            )

            score = self.fitness_func(self.positions[i])

            if score < self.alpha_score:

                self.delta_score = self.beta_score
                self.delta_pos = self.beta_pos.copy()

                self.beta_score = self.alpha_score
                self.beta_pos = self.alpha_pos.copy()

                self.alpha_score = score
                self.alpha_pos = self.positions[i].copy()

            elif score < self.beta_score:

                self.delta_score = self.beta_score
                self.delta_pos = self.beta_pos.copy()

                self.beta_score = score
                self.beta_pos = self.positions[i].copy()

            elif score < self.delta_score:

                self.delta_score = score
                self.delta_pos = self.positions[i].copy()


def simple_bowl_function(coordinates):
    return np.sum(coordinates ** 2)


if __name__ == "__main__":

    optimizer = GreyWolfOptimizerTracker(
        fitness_function=simple_bowl_function,
        num_wolves=8,
        dimensions=2,
        max_iter=5,
        lb=-10,
        ub=10
    )
    print("Somagutta Rakshitha Reddy _1BF24CS296")
    optimizer.hunt()
