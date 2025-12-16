from googleapiclient.discovery import build


def get_top_recipe_videos(recipe_name, api_key, max_results=3):

    youtube = build(
        "youtube",
        "v3",
        developerKey=api_key
    )

    # -----------------------------
    # Search Videos
    # -----------------------------
    search_response = youtube.search().list(
        q=f"{recipe_name} indian recipe",
        part="snippet",
        type="video",
        maxResults=10
    ).execute()

    video_map = {}

    for item in search_response["items"]:
        video_id = item["id"]["videoId"]
        video_map[video_id] = {
            "title": item["snippet"]["title"],
            "channel": item["snippet"]["channelTitle"],
        }

    video_ids = list(video_map.keys())

    if not video_ids:
        return []

    # -----------------------------
    # Fetch Video Statistics
    # -----------------------------
    stats_response = youtube.videos().list(
        part="statistics",
        id=",".join(video_ids)
    ).execute()

    ranked_videos = []

    for item in stats_response["items"]:
        stats = item["statistics"]

        views = int(stats.get("viewCount", 0))
        likes = int(stats.get("likeCount", 0))

        # Weighted popularity score
        popularity_score = (0.7 * views) + (0.3 * likes)

        ranked_videos.append({
            "video_id": item["id"],
            "title": video_map[item["id"]]["title"],
            "channel": video_map[item["id"]]["channel"],
            "views": views,
            "likes": likes,
            "score": popularity_score
        })

    # -----------------------------
    # Sort & Return Top N
    # -----------------------------
    ranked_videos.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked_videos[:max_results]
