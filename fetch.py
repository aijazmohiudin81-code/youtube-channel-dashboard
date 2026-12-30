from getpass import getpass
import pandas as pd
from googleapiclient.discovery import build

yt = build("youtube", "v3", developerKey=getpass("Paste API key: ").strip())

# Find the channel's list of uploads
ch = yt.channels().list(part="contentDetails", forHandle="@AlexTheAnalyst").execute()
uploads = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]

# Collect all video IDs, 50 at a time
ids, token = [], None
while True:
    r = yt.playlistItems().list(part="contentDetails", playlistId=uploads,
                                maxResults=50, pageToken=token).execute()
    ids += [i["contentDetails"]["videoId"] for i in r["items"]]
    token = r.get("nextPageToken")
    if not token:
        break

# Get the details of each video
rows = []
for i in range(0, len(ids), 50):
    r = yt.videos().list(part="snippet,statistics,contentDetails",
                         id=",".join(ids[i:i+50])).execute()
    for v in r["items"]:
        s = v["statistics"]
        rows.append({
            "title": v["snippet"]["title"],
            "published": v["snippet"]["publishedAt"],
            "duration": v["contentDetails"].get("duration", "PT0S"),
            "views": s.get("viewCount", 0),
            "likes": s.get("likeCount", 0),
            "comments": s.get("commentCount", 0),
        })

pd.DataFrame(rows).to_csv("videos.csv", index=False)
print("Saved", len(rows), "videos")
