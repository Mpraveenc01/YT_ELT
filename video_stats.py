import requests
import json
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="./.env")

API_KEY = os.getenv("API_KEY")

# CHANNEL_HANDLE = input("enter your search--")
# max_results =  int(input("enter how many results you want"))
max_results = 50


def get_playlist_id():
  
    try:
    
        url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle=MrBeast&key={API_KEY}"

        response = requests.get(url)

        response.raise_for_status()

        data = response.json()
   
        # print("data : ",data)

        print(json.dumps(data,indent=4))

        channel_items = data["items"][0]
        print("channel_items",channel_items)

        channel_playlistId = channel_items["contentDetails"]["relatedPlaylists"][ "uploads"]

        return channel_playlistId

    except requests.exceptions.RequestException as e:
        raise e

# def get_video_id(playlistId):

    video_ids = []

    pageToken = None

    base_url = f"https://youtube.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults={max_results}&playlistId={playlistId}&key={API_KEY}"
    # print("base_url : ",base_url)
    try:
        
        while True:

            url  =  base_url

            if pageToken:
                url += f"&pageToken={pageToken}" 

            response = requests.get(url)

            response.raise_for_status()

            data = response.json()
            # print(json.dumps(data,indent=4))

            for i in data.get('items', []):
                video_id = i['contentDetails']['videoId']
                video_ids.append(video_id)

            pageToken = data.get("nextPageToken")

            if not pageToken:
                break

        return video_ids
  


    except requests.exceptions.RequestException as e:
        raise e


 

# if __name__ == "__main__":
    playlistId = get_playlist_id()
    print("playlistId :", playlistId)

    video_ids = get_video_id(playlistId)
    print("video_ids:", video_ids)


    # playlistId =get_playlist_id()
    # print("playlistId : ",playlistId)
    # # playlistId='PLu0W_9lII9agwh1XjRt242xIpHhPT2llg'
    # print(get_video_id(playlistId))


def get_video_id(playlistId):
    video_ids = []
    pageToken = None
    base_url = f"https://youtube.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults={max_results}&playlistId={playlistId}&key={API_KEY}"

    try:
        while True:
            url = base_url
            if pageToken:
                url += f"&pageToken={pageToken}"

            # print("Fetching URL:", url)   # debug print
            response = requests.get(url, timeout=15)
            response.raise_for_status()

            data = response.json()
            if "items" not in data:
                print("No items in response:", json.dumps(data, indent=4))
                break

            for i in data.get('items', []):
                video_id = i['contentDetails']['videoId']
                video_ids.append(video_id)

            pageToken = data.get("nextPageToken")
            if not pageToken:
                break

        return video_ids
        print(video_ids)

    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        return []


    


if __name__ == "__main__":
    playlistId = get_playlist_id()
    # print("playlistId :", playlistId)

    video_ids = get_video_id(playlistId)
    # print("video_ids:", video_ids)   # <- make sure it prints a list








