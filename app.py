import streamlit as st
import pandas as pd

st.set_page_config(page_title="고객 이탈 대시보드", layout="wide")

@st.cache_data
def load_data():
    path = "/content/drive/MyDrive/online_retail_project/data/processed"
    return pd.read_csv(f"{path}/marketing_target_list.csv")

df = load_data()

st.title("🎯 고객 이탈 위험 대시보드")
st.caption("Online Retail II · RFM 세그먼트 × 이탈확률 기반 리텐션 타겟팅")

total_risk = df["Revenue_at_Risk"].sum()
c1, c2, c3, c4 = st.columns(4)
c1.metric("타겟 고객 수", f"{len(df):,}명")
c2.metric("위험 매출액 합계", f"£{total_risk:,.0f}")
c3.metric("평균 이탈확률", f"{df['Churn_Proba'].mean():.1%}")
c4.metric("최대 단일 위험", f"£{df['Revenue_at_Risk'].max():,.0f}")

st.divider()

st.subheader("타겟 리스트 필터")
min_proba = st.slider("이탈확률 하한선", 0.0, 1.0, 0.4, step=0.05)
filtered = df[df["Churn_Proba"] >= min_proba].sort_values("Revenue_at_Risk", ascending=False)
st.write(f"**{len(filtered):,}명** 표시 중 · 위험매출 합계 **£{filtered['Revenue_at_Risk'].sum():,.0f}**")

show_cols = ["Customer ID", "Segment", "Recency", "Frequency", "Monetary", "Churn_Proba", "Revenue_at_Risk"]
st.dataframe(
    filtered[show_cols].style.format({
        "Customer ID": "{:.0f}",
        "Monetary": "£{:,.0f}",
        "Churn_Proba": "{:.1%}",
        "Revenue_at_Risk": "£{:,.0f}"
    }),
    use_container_width=True, height=500
)

csv = filtered[show_cols].to_csv(index=False).encode("utf-8")
st.download_button("📥 타겟 리스트 CSV 다운로드", data=csv,
                   file_name="marketing_targets.csv", mime="text/csv")
