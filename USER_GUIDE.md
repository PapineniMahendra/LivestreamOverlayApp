text
# User Guide

## App Overview

This app allows you to play a livestream in your browser and create/manage overlay text and images on top of the video.

---

## How to Use

### 1. Set up the App

- Start MongoDB and run both backend and frontend as described in the README.

### 2. Enter the RTSP/HLS Stream URL

- Paste a valid HLS stream URL (`.m3u8`). RTSP is not directly supported by browsers—proxy with a media server if needed.
- Example public URL:
https://test-streams.mux.dev/x36xhzz/x36xhzz.m3u8

text
- Click “Go Live.” The stream plays in the video player.

### 3. Add and Edit Overlays

- Use the Overlay Editor to add:
- **Text overlays:** Enter text and click "Add Text".
- **Logo/image overlays:** Enter an image URL and click "Add Logo".
- Click, drag, and resize overlays in the overlay canvas.

### 4. Save and Restore Overlays

- Click “Save Overlays” to store your overlays in the backend.
- On reload, overlays are fetched and restored automatically.

### 5. Video Player Controls

- Click play/pause and adjust volume with the standard video controls.
- Overlays remain visible and interactive above the video.

---

## Troubleshooting

- If the video does not play, check the stream URL or use the provided test URL.
- If overlays do not save, ensure both backend and MongoDB are running.
- If you see CORS/network errors, confirm backend allows requests from the frontend.

## Screenshots

*## Screenshots

## Landing Page Screenshot

![Landing Page](assets/Screenshot1.png)

Overlay editor in action:
![Overlay Editor](assets/Screenshot2.png)*