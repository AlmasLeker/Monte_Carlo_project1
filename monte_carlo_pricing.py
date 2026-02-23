import numpy as np
import matplotlib.pyplot as plt

class MonteCarloPricing:
    def __init__(self, S0, K, T, r, sigma, num_simulations=10000):
        self.S0 = S0  # Initial stock price
        self.K = K    # Strike price
        self.T = T    # Time to maturity
        self.r = r    # Risk-free interest rate
        self.sigma = sigma  # Volatility
        self.num_simulations = num_simulations

    def simulate(self):
        # Generate random numbers for simulations
        Z = np.random.normal(0, 1, self.num_simulations)
        # Calculate stock price at maturity
        ST = self.S0 * np.exp((self.r - 0.5 * self.sigma ** 2) * self.T + self.sigma * np.sqrt(self.T) * Z)
        return ST

    def calculate_option_price(self):
        ST = self.simulate()
        # Calculate the payoff for European call option
        payoffs = np.maximum(ST - self.K, 0)
        # Discount the payoffs back to present value
        option_price = np.exp(-self.r * self.T) * np.mean(payoffs)
        return option_price

    def plot_simulation(self):
        ST = self.simulate()
        plt.hist(ST, bins=50, alpha=0.75)
        plt.title('Histogram of Simulated Stock Prices at Maturity')
        plt.xlabel('Stock Price')
        plt.ylabel('Frequency')
        plt.grid()
        plt.show()

# Example usage:
if __name__ == '__main__':
    model = MonteCarloPricing(S0=100, K=100, T=1, r=0.05, sigma=0.2, num_simulations=10000)
    option_price = model.calculate_option_price()
    print(f'Monte Carlo estimated call option price: {option_price}')