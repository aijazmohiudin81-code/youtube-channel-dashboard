import isodate
import pandas as pd
import plotly.express as px
import streamlit as st

df = pd.read_csv("videos.csv")
df["published"] = pd.to_datetime(df["published"]).dt.tz_convert("Asia/Kolkata")
df["minutes"] = df["duration"].apply(lambda d: isodate.parse_duration(d).total_seconds() / 60)
df["engagement"] = (df["likes"] + df["comments"]) / df["views"] * 100
df["day"] = df["published"].dt.day_name()
df["year"] = df["published"].dt.year

st.title("Alex The Analyst: Channel Dashboard")
years = sorted(df["year"].unique())
picked = st.multiselect("Year", years, default=years)
df = df[df["year"].isin(picked)]

a, b, c = st.columns(3)
a.metric("Videos", len(df))
b.metric("Median views", f"{df['views'].median():,.0f}")
c.metric("Median engagement", f"{df['engagement'].median():.2f}%")

def top10(col, title):
    fig = px.bar(df.nlargest(10, col), x=col, y="title", orientation="h", title=title)
    fig.update_yaxes(categoryorder="total ascending")
    st.plotly_chart(fig)

top10("views", "1. Top 10 videos by views")

st.plotly_chart(px.scatter(df, x="minutes", y="views", log_x=True, log_y=True,
                           hover_name="title", title="2. Video length vs views"))

order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
day = df.groupby("day", as_index=False)["views"].median()
st.plotly_chart(px.bar(day, x="day", y="views", category_orders={"day": order},
                       title="3. Median views by posting day (IST)"))

top10("engagement", "4. Top 10 videos by engagement rate (%)")
