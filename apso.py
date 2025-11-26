import numpy as np

def calculate_returns(prices):
    return prices.pct_change().dropna()

def portfolio_metrics(returns, weights):
    port_returns = (returns * weights).sum(axis=1)
    volatility = port_returns.std()
    max_drawdown = ((port_returns.cumsum().cummax() - port_returns.cumsum()).max())
    var_95 = -np.percentile(port_returns, 5)
    return volatility, max_drawdown, abs(var_95)

def optimize_portfolio(price_df):
    returns = calculate_returns(price_df)
    n_assets = returns.shape[1]
    n_particles = 30
    n_iterations = 100
    w = np.random.dirichlet(np.ones(n_assets), size=n_particles)

    best_weights = None
    best_score = float("inf")

    for i in range(n_iterations):
        for weights in w:
            vol, dd, var = portfolio_metrics(returns, weights)
            score = vol + dd + var
            if score < best_score:
                best_score = score
                best_weights = weights.copy()

        # Introduce slight adaptive perturbation
        w += np.random.normal(0, 0.01, w.shape)
        w = np.clip(w, 0, 1)
        w = w / w.sum(axis=1, keepdims=True)

    final_vol, final_dd, final_var = portfolio_metrics(returns, best_weights)
    return best_weights, [final_vol, final_dd, final_var]
