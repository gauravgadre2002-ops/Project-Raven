import requests
from config import YOUTUBE_API_KEY

def get_latest_video():

    channel_id = ""

    url = (
        "https://www.googleapis.com/youtube/v3/search"
        f"?key={YOUTUBE_API_KEY}"
        f"&channelId={channel_id}"
        "&part=snippet,id"
        "&order=date"
        "&maxResults=1"
    )

    response = requests.get(url).json()

    print(response)   # debug

    title = response["items"][0]["snippet"]["title"]
    video_id = response["items"][0]["id"]["videoId"]

    return title, video_id