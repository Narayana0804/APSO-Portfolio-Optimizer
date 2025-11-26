import matplotlib.pyplot as plt
import seaborn as sns

def save_pie_chart(weights, asset_names, output_path="static/pie_chart.png"):
    plt.figure(figsize=(6, 6))
    colors = sns.color_palette("pastel")[0:len(weights)]
    plt.pie(weights, labels=asset_names, autopct='%1.1f%%', startangle=140, colors=colors)
    plt.title("Optimized Portfolio Allocation")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

def save_cumulative_return_chart(df_prices, weights, output_path="static/cum_return.png"):
    norm_prices = df_prices / df_prices.iloc[0]
    portfolio_returns = (norm_prices * weights).sum(axis=1)

    plt.figure(figsize=(10, 5))
    plt.plot(portfolio_returns.index, portfolio_returns, label="Portfolio", color='dodgerblue')
    plt.title("Cumulative Returns")
    plt.xlabel("Date")
    plt.ylabel("Portfolio Value")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()

def save_risk_bar_chart(risks, labels, output_path="static/risk_chart.png"):
    plt.figure(figsize=(6, 4))
    sns.barplot(x=labels, y=risks, palette="mako")

    for i, v in enumerate(risks):
        plt.text(i, v + 0.01, f'{v:.4f}', ha='center', va='bottom', fontsize=9)

    plt.title("Portfolio Risk Metrics")
    plt.ylabel("Value")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
