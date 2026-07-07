# Orchestration Framework for Financial Agents: From Algorithmic Trading to Agentic Trading

## Overview

This repository contains the implementation of the research paper: ["Orchestration Framework for Financial Agents: From Algorithmic Trading to Agentic Trading"](https://arxiv.org/pdf/2512.02227v1). The paper proposes a novel orchestration framework designed to democratize financial intelligence by mapping components of traditional algorithmic trading systems to autonomous agents. By leveraging artificial intelligence and agent-based architectures, this framework aims to simplify the development and deployment of robust trading systems for stock and cryptocurrency markets.

### Key Concepts

The core idea of the framework is to introduce specialized financial agents that work collaboratively to perform various tasks involved in trading. These tasks include planning, risk assessment, portfolio management, execution, auditing, and more. The framework consists of the following agents:
- **Planner Agent**: Develops trading strategies based on historical and real-time market data.
- **Orchestrator Agent**: Coordinates interactions between agents and optimizes workflows.
- **Alpha Agents**: Generate trading signals by identifying market patterns and opportunities.
- **Risk Agents**: Evaluate and manage risks associated with trading decisions.
- **Portfolio Agents**: Handle portfolio allocation and optimization.
- **Backtest Agents**: Simulate trading strategies on historical data to evaluate performance.
- **Execution Agents**: Place orders in the market based on decisions made by other agents.
- **Audit Agents**: Monitor trading activity for compliance and performance metrics.
- **Memory Agent**: Stores historical data and trading logs for future reference.

The framework is demonstrated using two examples:
1. **Stock Trading (Hourly Data)**: Achieved a return of 20.42%, Sharpe ratio of 2.63, and maximum drawdown of -3.59%, outperforming the S&P 500 index return of 15.97%.
2. **BTC Trading (Minute Data)**: Achieved a return of 8.39%, Sharpe ratio of 0.38, and maximum drawdown of -2.80%, outperforming Bitcoin's price increase of 3.80%.

---

## Repository Contents

This repository provides the following:
1. **Agent Implementations**: Python scripts for each of the financial agents, including their respective functions and workflows.
2. **Data Preprocessing**: Code for preparing datasets for stock and cryptocurrency trading tasks.
3. **Backtesting Framework**: Tools for simulating trading strategies on historical data to evaluate their performance.
4. **Trading Strategies**: Example strategies for stock trading and cryptocurrency trading.
5. **Performance Evaluation**: Scripts to compute metrics such as return, Sharpe ratio, and maximum drawdown.

---

## Installation

To use the code provided in this repository, follow these steps:

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/Open-Finance-Lab/AgenticTrading.git
   cd AgenticTrading
   ```

2. **Install Dependencies**:
   Ensure you have Python installed (preferably version 3.8 or later). Install the required Python libraries using:
   ```bash
   pip install -r requirements.txt
   ```

3. **Download Dataset**:
   The repository provides data preprocessing scripts. Ensure that you have access to stock and cryptocurrency historical datasets and place them in the appropriate directory.

---

## Getting Started

Here is a quick guide to running the code:

### Step 1: Data Preprocessing
Use the provided scripts to clean and prepare the stock and cryptocurrency data. Execute:
```bash
python preprocess_data.py --input_path <data_file> --output_path <processed_data_file>
```

### Step 2: Backtesting Trading Strategies
Run the backtesting module to evaluate trading strategies:
```bash
python backtest.py --strategy <strategy_name> --data <processed_data_file>
```

### Step 3: Live Trading Simulation
Use the orchestrator to simulate live trading:
```bash
python orchestrator.py --config <config_file>
```

---

## Results

### Stock Trading (Hourly Data: April 2024 - December 2024)
- **Return**: 20.42%
- **Sharpe Ratio**: 2.63
- **Maximum Drawdown**: -3.59%
- **Benchmark (S&P 500 Index)**: 15.97%

### BTC Trading (Minute Data: July 27, 2025 - August 13, 2025)
- **Return**: 8.39%
- **Sharpe Ratio**: 0.38
- **Maximum Drawdown**: -2.80%
- **Benchmark (BTC Price Increase)**: 3.80%

---

## Code Structure

The repository is organized as follows:
```
AgenticTrading/
├── agents/
│   ├── alpha_agent.py
│   ├── risk_agent.py
│   ├── portfolio_agent.py
│   ├── execution_agent.py
│   ├── audit_agent.py
│   ├── memory_agent.py
│   └── orchestrator_agent.py
├── data/
│   ├── preprocess_data.py
│   └── sample_dataset.csv
├── strategies/
│   ├── stock_strategy.py
│   └── crypto_strategy.py
├── backtest/
│   └── backtest.py
├── configs/
│   └── config.json
├── requirements.txt
└── README.md
```

---

## Contributing

We welcome contributions to improve the framework and add new features. If you would like to contribute:
1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Submit a pull request detailing your changes.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## Citation

If you use this framework in your research, please cite the original paper:
```
@article{li2023orchestration,
  title={Orchestration Framework for Financial Agents: From Algorithmic Trading to Agentic Trading},
  author={Jifeng Li, Arnav Grover, Abraham Alpuerto, Yupeng Cao, Xiao-Yang Liu},
  journal={arXiv preprint arXiv:2512.02227v1},
  year={2023}
}
```

---

## Contact

For questions or feedback, please contact:
- Jifeng Li: [jifeng.li@domain.com](mailto:jifeng.li@domain.com)
- Project Repository: [AgenticTrading GitHub](https://github.com/Open-Finance-Lab/AgenticTrading)