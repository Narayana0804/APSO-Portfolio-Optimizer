from flask import Flask, render_template, request
import os
import pandas as pd
from apso import optimize_portfolio
from visualizer import save_pie_chart, save_cumulative_return_chart, save_risk_bar_chart

app = Flask(__name__)

DATA_DIR = "data"
STOCK_FILES = [f for f in os.listdir(DATA_DIR) if f.endswith('.csv') and f != "stock_metadata.csv"]
print("📂 Detected CSV files:", STOCK_FILES)


@app.route('/')
def index():
    return render_template("index.html", stocks=STOCK_FILES)

@app.route('/result', methods=['POST'])
def result():
    selected_stocks = request.form.getlist("stocks")
    price_data = []

    for stock in selected_stocks:
        try:
            # Load CSV
            df = pd.read_csv(os.path.join(DATA_DIR, stock))

            # Parse Date column (in case it's not index already)
            if 'Date' in df.columns:
                df['Date'] = pd.to_datetime(df['Date'])
                df.set_index('Date', inplace=True)
            else:
                raise ValueError(f"'Date' column missing in {stock}")

            # Use 'Close' or fallback to 'Adj Close'
            close_col = 'Close' if 'Close' in df.columns else 'Adj Close' if 'Adj Close' in df.columns else None
            if close_col is None:
                raise ValueError(f"No 'Close' or 'Adj Close' in {stock}")

            # Append renamed series
            price_data.append(df[close_col].rename(stock.replace(".csv", "")))

        except Exception as e:
            print(f"Error loading {stock}: {e}")
            continue

    if not price_data:
        return "No valid stock data selected or parsed. Please check your CSV files.", 400

    # Combine data
    df_prices = pd.concat(price_data, axis=1).dropna()

    # APSO optimization
    weights, risks = optimize_portfolio(df_prices)

    # Visualizations
    asset_names = df_prices.columns.tolist()
    save_pie_chart(weights, asset_names)
    save_cumulative_return_chart(df_prices, weights)
    save_risk_bar_chart(risks, ['Volatility', 'Max Drawdown', 'VaR'])

    return render_template("result.html",
                           weights=zip(asset_names, weights),
                           risks=zip(['Volatility', 'Max Drawdown', 'VaR'], risks))


if __name__ == '__main__':
    app.run(debug=True)
