# 🤖 A-MIA (Autonomous Multi-modal Investment Agent)

A high-precision swing trading agent for US Equities that combines time-series foundation models with financial LLMs to provide reasoned trade signals.

## 🎯 Project Overview

A-MIA is an AI-powered trading system that fuses:
- **Technical Analysis**: Google's TimesFM for zero-shot price forecasting
- **Sentiment Analysis**: GPT-4o-mini for financial news interpretation
- **Risk Management**: Modified Kelly Criterion with circuit breakers

The goal is to eliminate emotional bias and information overload in swing trading by providing data-driven, explainable trade recommendations.

## 🏗️ Architecture

**Type**: Modular Monolith
- **Backend**: Python 3.11+, FastAPI
- **Database**: Neon PostgreSQL with pgvector
- **Broker**: Alpaca API (Paper/Live Trading)
- **Models**: TimesFM (Local CPU), GPT-4o-mini
- **Orchestration**: LangGraph for agent state management

## 🚀 Current Status

**Phase**: Foundation Complete ✅
- Core connectivity established (Alpaca + Neon)
- Database schema with vector support
- Structured logging for explainability
- Async architecture for scalability

## 🛠️ Setup Instructions

### Prerequisites
- Python 3.11+ (Python 3.12 recommended)
- Alpaca Paper Trading Account
- Neon PostgreSQL Database
- OpenAI API Key

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/A-MIA.git
cd A-MIA
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**

Create a `.env` file in the project root:

```env
# Alpaca API Credentials
ALPACA_API_KEY=your_alpaca_api_key
ALPACA_SECRET_KEY=your_alpaca_secret_key
ALPACA_PAPER=true

# Neon PostgreSQL Database
DATABASE_URL=postgresql://user:pass@host/db?sslmode=require

# OpenAI API Key
OPENAI_API_KEY=your_openai_api_key

# Configuration
ENV=development
LOG_LEVEL=INFO
```

5. **Verify setup**
```bash
python -c "from app.config import settings; print('✅ Configuration loaded')"
```

## 📂 Project Structure

```
A-MIA/
├── app/
│   ├── agents/          # LangGraph reasoning loops
│   ├── predictors/      # TimesFM and sentiment modules
│   ├── risk/            # Risk management logic
│   ├── broker.py        # Alpaca API wrapper
│   ├── config.py        # Configuration management
│   ├── database.py      # Database connection
│   ├── exceptions.py    # Custom exceptions
│   ├── logger.py        # Structured logging
│   └── models.py        # SQLAlchemy models
├── scripts/             # Utility scripts
├── tests/               # Test suite
└── requirements.txt     # Dependencies
```

## 🚨 Risk Management

- Max loss per trade: 2%
- Position sizing: Modified Kelly Criterion
- Circuit breakers for anomalous signals
- Full explainability for every trade decision

## 💰 Cost Structure

- **Alpaca**: Free (Paper Trading)
- **Neon DB**: Free tier (0.5GB storage)
- **OpenAI**: ~$0.50/month (GPT-4o-mini)
- **TimesFM**: Free (Local CPU execution)

**Total**: < $1/month during development

## 🔐 Security

- All API keys stored in `.env` (never committed)
- Database connections use SSL
- Paper trading mode by default
- Audit logs for all trades

## 🤝 Contributing

This is a personal portfolio project. Feedback and suggestions are welcome via issues.

## 📄 License

This is a personal portfolio project for educational purposes.

## 🎯 Roadmap

- [x] Core connectivity and infrastructure
- [ ] Historical data pipeline
- [ ] TimesFM integration
- [ ] Sentiment analysis engine
- [ ] Multi-modal signal fusion
- [ ] Risk management system
- [ ] Live trading dashboard
- [ ] Automated deployment

## 📧 Contact

For questions or collaboration inquiries, please open an issue.
