import pandas as pd
from expense_data import load_expenses
from expense_prompt import expense_prompt

def analyze_expenses():
    df = load_expenses()
    table = df.to_string(index=False)

    # Mock response instead of OpenAI API call
    mock_output = f"""
AI Expense Compliance Audit Report

Based on the expense data:
{table}

Tasks Completed:
1. ✅ Expense Policy Compliance Check:
   - Travel expenses: All within $500 limit
   - Meal expenses: All within $100 limit  
   - Training expenses: All within $1000 limit

2. 🔍 Items Flagged for Review:
   - None - all expenses appear compliant

3. 📋 Summary for Finance Team:
   - Total expenses: ${df['Amount'].sum():.2f}
   - All expenses comply with company policy
   - No violations detected
   - Employee expense submission is approved

This is a mock AI response for demonstration purposes.
"""
    
    return df, mock_output
