
# API Documentation

## Overview

The backend provides a RESTful API for managing overlays and the current stream URL.

---

## Endpoints

### Overlay CRUD

#### Create Overlay

**POST** `/api/overlays`

- Body (JSON):
{
"type": "text",
"content": "Sample Overlay",
"position": { "x": 50, "y": 100 },
"size": { "width": 200, "height": 60 },
"color": "#00FF00"
}

text
- Success: `201 {"message": "Overlay created"}`

#### List All Overlays

**GET** `/api/overlays`

- Success: `200`  
Returns array of overlays:
[
{
"_id": "653807d12d2fd4522519eea3",
"type": "text",
"content": "Sample Overlay",
"position": { "x": 50, "y": 100 },
"size": { "width": 200, "height": 60 },
"color": "#00FF00"
}
]

text

#### Update Overlay

**PUT** `/api/overlays/<id>`

- Body (JSON): update any overlay fields as above
- Success: `200 {"message": "Overlay updated"}`

#### Delete Overlay

**DELETE** `/api/overlays/<id>`

- Success: `200 {"message": "Overlay deleted"}`

---

### Stream Settings

#### Set Stream URL

**POST** `/api/stream`

- Body (JSON):
{ "rtsp_url": "https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8" }

text
- Success: `201 {"message": "RTSP URL saved"}`

#### Get Stream URL

**GET** `/api/stream`

- Success: `200`
{ "_id": "...", "rtsp_url": "https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8" }

text

---

## Error Messages

- `400 Bad Request`: Returned if JSON is malformed or a required field is missing.
- Example:
{
"error": "Missing rtsp_url field"
}

text

## Notes

- All requests and responses are `application/json`.
- All overlay and stream operations are persisted in MongoDB.