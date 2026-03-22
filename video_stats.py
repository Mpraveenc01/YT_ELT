import requests
import json
from datetime import date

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

        # print(json.dumps(data,indent=4))

        channel_items = data["items"][0]
        # print("channel_items",channel_items)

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

 

def extract_video_data(video_ids):
    
    extracted_data = []

    def batch_lst(video_id_lst, batch_size):
        for video_id in range(0, len(video_id_lst), batch_size):
            yield video_id_lst[video_id : video_id + batch_size]

    try:
        for batch in batch_lst(video_ids, max_results):
            video_ids_str = ",".join(batch)

            url = f"https://youtube.googleapis.com/youtube/v3/videos?part=contentDetails&part=snippet&part=statistics&id={video_ids_str}&key={API_KEY}"

            response = requests.get(url)
            
            response.raise_for_status()
            
            data = response.json()

            for item in data.get('items', []):  

                video_id = item['id']
                snippet = item["snippet"]
                contentDetails = item["contentDetails"]
                statistics = item["statistics"]

                video_data = {
                    "video_id": video_id,
                    "title": snippet["title"],
                    "publishedAt": snippet["publishedAt"],
                    "duration": contentDetails["duration"],
                    "viewCount": statistics.get("viewCount", None),
                    "likeCount": statistics.get("likeCount", None),
                    "commentCount": statistics.get("commentCount", None),
                }

                extracted_data.append(video_data)

        return extracted_data


    except requests.exceptions.RequestException as e:
        raise e



def save_to_json(extracted_data):
    
    file_path = f"YT_data_{date.today()}.json"

    with open(file_path, "w", encoding="utf-8") as json_outfile:
        json.dump(extracted_data, json_outfile, indent=4, ensure_ascii=False)


def welcome():
    print("Welcome to the YouTube data extractor!")


if __name__ == "__main__":
    welcome()
    print("Starting data extraction...") #feature 2
    playlistId = get_playlist_id()
    # print("playlistId :", playlistId)

    video_ids = get_video_id(playlistId)
    # print("video_ids:", video_ids)   # <- make sure it prints a list

    video_data = extract_video_data(video_ids)
    # print("video_data:", video_data)
    print(save_to_json(video_data))
    print("data saved success")









