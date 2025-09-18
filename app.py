import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# -----------------------------------
# Load Data
# -----------------------------------
# @st.cache_data
def load_data():
    # Load only useful columns
    usecols = ["title", "abstract", "publish_time", "journal"]
    df = pd.read_csv("cord19_clean.csv")

    # Convert publish_time to datetime
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["year"] = df["publish_time"].dt.year

    # Optional: limit rows for faster loading (remove nrows later)
    # df = df.sample(n=100000, random_state=42)  # random sample
    return df

df = load_data()

# -----------------------------------
# Layout
# -----------------------------------
st.title("CORD-19 Research Metadata Explorer")
st.write("""
This interactive app lets you explore the **CORD-19 metadata.csv** dataset.  
You can filter, visualize, and analyze COVID-19 research papers over time, by journals, and keywords.
""")

# -----------------------------------
# Sample Data
# -----------------------------------
st.subheader("🔍 Sample of the Data")
n_rows = st.slider("Select number of rows to display:", 5, 50, 10)
st.write(df.head(n_rows))

# -----------------------------------
# Sidebar Controls
# -----------------------------------
st.sidebar.header("⚙️ Filters")

# Filter by Year
if "year" in df.columns:
    years = df["year"].dropna().unique()
    years = sorted([y for y in years if pd.notnull(y)])
    selected_year = st.sidebar.selectbox("Select a Year", [None] + years)
    if selected_year:
        df = df[df["year"] == selected_year]

# Filter by Journal
if "journal" in df.columns:
    journals = df["journal"].dropna().unique()
    journals = sorted(journals[:50])  # limit dropdown size
    selected_journal = st.sidebar.selectbox("Select a Journal", [None] + journals)
    if selected_journal:
        df = df[df["journal"] == selected_journal]

# -----------------------------------
# Visualizations
# -----------------------------------
st.subheader("📊 Visualizations")

# Publications over time
if "year" in df.columns:
    st.markdown("**Number of Publications by Year**")
    pub_counts = df["year"].value_counts().sort_index()
    fig, ax = plt.subplots()
    pub_counts.plot(kind="bar", ax=ax)
    ax.set_ylabel("Number of Papers")
    ax.set_xlabel("Year")
    st.pyplot(fig)

# Top journals
if "journal" in df.columns:
    st.markdown("**Top Journals**")
    top_journals = df["journal"].value_counts().head(10)
    fig, ax = plt.subplots()
    top_journals.plot(kind="bar", ax=ax)
    ax.set_ylabel("Number of Papers")
    ax.set_xlabel("Journal")
    st.pyplot(fig)

# Word cloud of titles
if "title" in df.columns:
    st.markdown("**Word Cloud of Paper Titles**")
    text = " ".join(df["title"].dropna().astype(str).tolist())
    wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)
