import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim

class AlphaAgent(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super(AlphaAgent, self).__init__()
        self.model = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, output_dim),
            nn.Tanh()
        )

    def forward(self, x):
        return self.model(x)

class RiskAgent:
    def __init__(self, max_risk):
        self.max_risk = max_risk

    def evaluate(self, portfolio_risk):
        return portfolio_risk <= self.max_risk

class PortfolioAgent:
    def __init__(self, initial_cash):
        self.cash = initial_cash
        self.holdings = {}

    def update(self, symbol, quantity, price):
        if symbol not in self.holdings:
            self.holdings[symbol] = 0
        self.holdings[symbol] += quantity
        self.cash -= quantity * price

    def calculate_value(self, prices):
        value = self.cash
        for symbol, quantity in self.holdings.items():
            value += quantity * prices.get(symbol, 0)
        return value

class ExecutionAgent:
    def execute(self, symbol, quantity, price):
        return symbol, quantity, price

class BacktestAgent:
    def __init__(self, historical_data):
        self.historical_data = historical_data

    def get_data(self, time_index):
        return self.historical_data[time_index]

class Orchestrator:
    def __init__(self, alpha_agent, risk_agent, portfolio_agent, execution_agent, backtest_agent):
        self.alpha_agent = alpha_agent
        self.risk_agent = risk_agent
        self.portfolio_agent = portfolio_agent
        self.execution_agent = execution_agent
        self.backtest_agent = backtest_agent

    def step(self, time_index):
        data = self.backtest_agent.get_data(time_index)
        features = torch.tensor(data['features'], dtype=torch.float32)
        predicted_action = self.alpha_agent(features).detach().numpy()

        symbol = data['symbol']
        price = data['price']
        quantity = int(predicted_action[0] * 10)  # Scale action to a tradeable quantity

        portfolio_risk = abs(quantity * price) / self.portfolio_agent.cash
        if self.risk_agent.evaluate(portfolio_risk):
            self.portfolio_agent.update(symbol, quantity, price)
            self.execution_agent.execute(symbol, quantity, price)

if __name__ == '__main__':
    # Dummy historical data
    historical_data = [
        {'features': [0.1, 0.2, 0.3], 'symbol': 'AAPL', 'price': 150},
        {'features': [0.2, 0.3, 0.4], 'symbol': 'AAPL', 'price': 152},
        {'features': [0.3, 0.4, 0.5], 'symbol': 'AAPL', 'price': 155},
    ]

    # Initialize agents
    alpha_agent = AlphaAgent(input_dim=3, hidden_dim=16, output_dim=1)
    risk_agent = RiskAgent(max_risk=0.1)
    portfolio_agent = PortfolioAgent(initial_cash=10000)
    execution_agent = ExecutionAgent()
    backtest_agent = BacktestAgent(historical_data)

    # Orchestrator
    orchestrator = Orchestrator(alpha_agent, risk_agent, portfolio_agent, execution_agent, backtest_agent)

    # Dummy training for AlphaAgent
    optimizer = optim.Adam(alpha_agent.parameters(), lr=0.01)
    criterion = nn.MSELoss()

    for epoch in range(10):
        for data in historical_data:
            features = torch.tensor(data['features'], dtype=torch.float32)
            target = torch.tensor([0.1], dtype=torch.float32)  # Dummy target
            optimizer.zero_grad()
            output = alpha_agent(features)
            loss = criterion(output, target)
            loss.backward()
            optimizer.step()

    # Backtesting
    for t in range(len(historical_data)):
        orchestrator.step(t)

    # Final portfolio value
    final_prices = {'AAPL': 160}
    final_value = portfolio_agent.calculate_value(final_prices)
    print(f"Final portfolio value: ${final_value:.2f}")