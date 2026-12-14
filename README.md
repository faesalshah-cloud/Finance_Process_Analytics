# Finance_Process_Analytics

**Shah Faisal | Finance & Analytics**
Illustrative finance process analytics covering P2P, O2C, R2R, working capital, financial controls and automated reconciliation using Python, SQL and Streamlit.


## Finance process analytics portfolio

Seven synthetic Indian business cases in INR: receivables, payables, P2P, O2C, bank reconciliation, financial close and working capital. See [business requirements and limitations](PROCESS_GUIDE.md).

Each case has a CSV in data/ and a SQLite query in sql/. The Python runner loads each dataset into a temporary SQLite source table and exports the results to outputs/. The shared Streamlit dashboard provides process selection, exception charts and CSV downloads.

```bash
pip install -r requirements.txt
python run.py
python -m unittest discover -s tests -v
streamlit run app.py
```

GitHub Actions validates all seven cases and publishes generated CSVs as a workflow artifact. For Streamlit Community Cloud select main and app.py. This is an educational portfolio, not a production accounting system.


## Live dashboard

[![Launch Streamlit dashboard](https://img.shields.io/badge/Streamlit-Launch%20dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://shah-finance-process.streamlit.app/)

[Open Finance Process Intelligence](https://shah-finance-process.streamlit.app/) — public synthetic-data demonstration. Deployment confirmed by the portfolio owner; independent browser verification pending.

### Explore the finance analytics portfolio

| Application | Live demo | Source |
|---|---|---|
| Financial Modelling Studio | [Launch](https://shah-financial-modelling.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Financial_Modelling) |
| FP&A Analytics Studio | [Launch](https://shah-fpna-analytics.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/FPNA_Analytics) |
| Finance Process Intelligence (this project) | [Launch](https://shah-finance-process.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Finance_Process_Analytics) |
| Corporate Finance Studio | [Launch](https://shah-corporate-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Corporate_Finance) |
| AI Finance Intelligence | [Launch](https://shah-ai-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/AI_Finance_Automation) |
| Infrastructure Finance Studio | [Launch](https://shah-infrastructure-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Infrastructure_Project_Finance) |


## Professional profile

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Shah%20Faisal-0A66C2?logo=linkedin)](https://www.linkedin.com/in/shahfaisal11/)

[Shah Faisal | Finance & Analytics](https://faesalshah-cloud.github.io/)
