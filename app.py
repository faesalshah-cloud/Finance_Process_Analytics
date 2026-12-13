import streamlit as st
from run import run
st.set_page_config(page_title="Finance Process Intelligence", layout="wide", initial_sidebar_state="expanded")
st.title("Finance Process Intelligence")
st.sidebar.caption("Shah Faisal | Finance & Analytics | Portfolio demonstration")
st.sidebar.markdown("[Source code](https://github.com/faesalshah-cloud/Finance_Process_Analytics)")
st.sidebar.info("Synthetic data only. Not financial advice or a production client system.")
st.caption('Synthetic transaction data • INR • Illustrative controls')
@st.cache_data(max_entries=1, show_spinner='Preparing financial datasets...')
def load():
    return run()
results=load()
key=st.sidebar.selectbox('Process',list(results),format_func=lambda x:x.replace('_',' ').title())
df=results[key]
st.metric('Records',len(df))
for col in ['status','ageing']:
    if col in df:
        st.bar_chart(df[col].value_counts())
        selected=st.multiselect(col,sorted(df[col].dropna().unique()))
        if selected:
            df=df[df[col].isin(selected)]
metrics={'receivables':['outstanding'],'payables':['outstanding','due_now','available_discount'],'p2p':['receipt_variance','price_variance'],'o2c':['unbilled','receivable'],'bank_reconciliation':['difference'],'financial_close':['delay_days'],'working_capital':['ccc','dso','dio','dpo']}
if key=='working_capital':
    st.line_chart(df.set_index('month')[metrics[key]])
else:
    st.bar_chart(df[metrics[key]])
st.dataframe(df,hide_index=True)
st.download_button('Download filtered CSV',df.to_csv(index=False),key+'.csv','text/csv')
