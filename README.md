# YouTube Channel Dashboard

https://youtube-channel-dashboard-6ay4mk4wknj4w8umueue5g.streamlit.app/

Goal: Find out what kind of videos on the Alex The Analyst
channel get the most views and engagement.

Questions:
1. Which 10 videos have the most views?
2. Do longer videos get more views?
3. Which posting day works best?
4. Which videos have the highest engagement rate?


## Project Summary

This project analyses 508 videos from the Alex The Analyst YouTube channel to find out which kinds of videos get the most views and engagement. I collected the data with the YouTube Data API, analysed it with Pandas, and built an interactive dashboard with Streamlit and Plotly.

## Key Findings

- **Most viewed:** [Top video title] leads with [number] views. The top 10 are mostly about [topic].
- **Video length:** Longer videos [do / do not] tend to get more views.
- **Posting day:** [Day] performs best, with [average or median] views of [number].
- **Engagement:** [Video or topic] has the highest engagement rate at [X]%.

## Tools Used

Python, YouTube Data API, Pandas, Plotly, Streamlit

## Files

- `fetch.py`: collects the video data
- `videos.csv`: the collected dataset
- `app.py`: the Streamlit dashboard
- `requirements.txt`: required libraries
