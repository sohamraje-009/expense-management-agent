# 💳 Expense Management Agent

This AI-powered agent helps employees and finance teams manage expense reports by:
- Extracting data from receipts
- Categorizing spending
- Checking policy compliance
- Preparing reimbursement summaries

## 🚀 Run Instructions

```bash
# Setup environment
python -m venv venv
source venv/bin/activate   # (Linux/Mac)
venv\Scripts\activate      # (Windows)

# Install dependencies
pip install openai langchain pandas streamlit

# Run the app
streamlit run app.py
