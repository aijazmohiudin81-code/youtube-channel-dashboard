# YouTube Channel Dashboard

**Live dashboard:** https://youtube-channel-dashboard-6ay4mk4wknj4w8umueue5g.streamlit.app/

## Project Summary

This project analyses 508 videos from the Alex The Analyst YouTube channel (January 2020 to December 2026) to find out which kinds of videos get the most views and engagement. I collected the data with the YouTube Data API, analysed it with Pandas, and built an interactive dashboard with Streamlit and Plotly.

## Overall Numbers

| Measure | Value |
|---|---|
| Videos analysed | 508 |
| Total views | About 87.9 million |
| Median views per video | 29,199 |
| Median engagement rate | 2.75% |

Engagement rate = (likes + comments) ÷ views × 100

## Key Findings

- **Most viewed:** "I Compared My Real Job to Google's AI Professional Certificate" leads with 5,484,713 views. Of the top 10, four are about SQL, three about Google's AI certificate, two about becoming a data analyst and one about Excel.
- **Video length:** Longer videos do not tend to get more views. 10–20 minute videos have the highest median (about 42,900), and videos over 60 minutes the lowest (9,788).
- **Posting day:** Tuesday is the most common day (315 videos) and has a median of 41,132 views. Sunday's median is higher, but it is based on only 3 videos, so it is not reliable.
- **Engagement:** "2020 Year End Review + Upcoming Giveaway Details" has the highest rate at 15%, though it has only 1,600 views. By length, videos up to 1 minute have the highest median engagement (5.17%).

## Limitations

- Older videos have had more time to collect views.
- These results show patterns, not causes.
- The data is a saved snapshot and does not update automatically.

## Tools Used

Python, YouTube Data API, Pandas, Plotly, Streamlit

## Files

- `fetch.py`: collects the video data
- `videos.csv`: the collected dataset
- `app.py`: the Streamlit dashboard
- `requirements.txt`: required libraries

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

To refresh the data, run `python fetch.py` and enter your YouTube Data API key when asked.
