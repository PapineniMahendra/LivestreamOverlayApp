def serialize_overlay(overlay):
    return {
        "_id": str(overlay["_id"]),
        "type": overlay.get("type", "text"),
        "content": overlay.get("content", overlay.get("text", "")),  # fallback to text
        "position": overlay.get("position", {}),
        "size": overlay.get("size", {}),
        "color": overlay.get("color", "#FFFFFF")
    }

def serialize_stream_settings(setting):
    return {
        "_id": str(setting["_id"]),
        "rtsp_url": setting["rtsp_url"]
    }
