# Portfolio Analytics: User Guide

Portfolio Analytics turns a portfolio file into a full picture of value, risk and history in seconds, and lets you ask an AI Copilot about it in plain English. **Every number is calculated by tested Python; the AI only explains it.** Open it at [samuel-anyan-p-analytics.streamlit.app](https://samuel-anyan-p-analytics.streamlit.app/).

## Getting started

### Start in one minute

1. Click **Full ETF Analysis Demo** (or **Load Holdings** / **Load Transactions**) in *Demo Portfolios* at the top.
2. Or use **1. Build Your Portfolio** to upload a CSV/XLSX, type holdings in, or combine several account files.
3. Pick a **Historical window** (1, 3, 5 or 10 years). Live market prices are on by default.
4. The app checks the data, accepts the portfolio and fills the dashboard below.

### What you see on screen

- **Demo Portfolios:** four cards (Holdings, Transactions, SPY and QQQ constituents) load sample data in one click.
- **Workspace switch:** toggle between **Portfolio dashboard** and **Deep Analytics**.
- **Main area (left):** your portfolio, its charts and any scenario results.
- **AI Copilot pane (right):** click **AI Copilot · questions and scenarios** to open the chat.

## Dashboard

The **Portfolio dashboard**, top to bottom:

- **Data Quality / Trust:** flags stale prices, missing FX or unclear data before you rely on the numbers.
- **Parser & Portfolio State:** what was detected (holdings or transactions), parser confidence, open positions, missing prices.
- **Portfolio Summary:** Equity, Cash, Gross Exposure, Net Exposure.
- **Risk Snapshot:** Volatility, 1-day VaR, Expected Shortfall, Max Drawdown.
- **Allocation & Risk:** two donuts, where your money sits vs where your risk comes from.
- **Historical Behaviour:** growth and drawdown charts over the chosen window.
- **Diversification & Exposure:** correlation heatmap and long/short exposure bars.
- **Historical Combination Risk:** pick tickers and see which groups were historically safest together.
- **Latest Scenario:** appears after a what-if, showing before vs after.

## Metrics

| Metric | What it tells you |
| --- | --- |
| Equity | Total value of the account: positions plus cash |
| Gross / Net Exposure | Money at work in the market; net offsets shorts against longs |
| Unrealised P&L | Gain or loss on what you still hold versus what you paid |
| Annualised Volatility | How much the portfolio typically swings in a year |
| 1-Day VaR (95%) | A bad day's loss: exceeded on only 1 day in 20, historically |
| Expected Shortfall (95%) | The average loss on those worst 1-in-20 days |
| Max Drawdown | The biggest peak-to-trough fall in the chosen window |
| Sharpe Ratio | Return earned per unit of risk taken |
| Correlation | Whether holdings move together (1) or offset each other (below 0) |
| Risk Contribution | Which holdings drive most of the portfolio's risk |

All values are in USD, converted with historical FX where needed.

## Deep Analytics

Switch the workspace to **Deep Analytics** for six views of the same portfolio, with no re-upload:

- **Overview:** value, unrealised P&L, top-five concentration, and splits by asset class, sector and country.
- **Performance & Macro:** history modes (simulate today's holdings, or the actual account path) and market context.
- **Drivers:** a waterfall of which holdings, sectors or countries drive your gains and losses.
- **Exposure:** look through ETFs like SPY and QQQ to see your true exposure to a stock such as NVDA.
- **Risk:** volatility and risk drivers in more depth.
- **Discover:** automatic findings on what matters, why, and where to look next, with one-click links to the chart or a Copilot question.

## AI Copilot

Open the pane on the right, tick the consent box, type a question and press **Ask Copilot**. It can:

- **Look things up:** "Which holdings have the largest weights?"
- **Explain results:** "Why is my VaR high?" or "What caused my drawdown in 2020?"
- **Run what-ifs:** "What if NVDA falls 25%?", "What if rates rise 100 bps and I halve NVDA?", "Target 10% annual volatility."
- **Keep context:** follow-ups build on the last scenario; your real portfolio never changes.

Use **Reset scenario** or **Clear chat** to start over. The public demo allows 5 AI questions per network.

## Good to know

- **AI explains, Python calculates:** answers are reproducible, not AI guesses.
- **Transactions beat snapshots:** a trade history shows real past performance; a holdings snapshot can only reconstruct today's positions.
- **Honest gaps:** missing data is flagged, never invented.
- **Not advice:** risk figures describe the past and are not forecasts.
