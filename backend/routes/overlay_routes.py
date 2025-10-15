from flask import Blueprint, request, jsonify
from utils.db import overlay_collection, stream_settings_collection
from bson import ObjectId
from models.overlay_model import serialize_overlay, serialize_stream_settings

overlay_bp = Blueprint('overlay_bp', __name__)

# Overlays CRUD
@overlay_bp.route("/overlays", methods=["POST"])
def create_overlay():
    data = request.json
    overlay_collection.insert_one(data)
    return jsonify({"message": "Overlay created"}), 201

@overlay_bp.route("/overlays", methods=["GET"])
def get_overlays():
    overlays = list(overlay_collection.find())
    return jsonify([serialize_overlay(o) for o in overlays]), 200

@overlay_bp.route("/overlays/<id>", methods=["PUT"])
def update_overlay(id):
    try:
        data = request.json
        result = overlay_collection.update_one({"_id": ObjectId(id)}, {"$set": data})
        if result.matched_count == 0:
            return jsonify({"error": "Overlay not found"}), 404
        return jsonify({"message": "Overlay updated"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@overlay_bp.route("/overlays/<id>", methods=["DELETE"])
def delete_overlay(id):
    overlay_collection.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Overlay deleted"}), 200

# RTSP Stream Settings (for storing/reading stream URL)
@overlay_bp.route("/stream", methods=["POST"])
def set_stream_url():
    data = request.json
    if not data.get("rtsp_url"):
        return jsonify({"error": "Missing rtsp_url field"}), 400
    stream_settings_collection.delete_many({})  # Only one active setting supported
    stream_settings_collection.insert_one({"rtsp_url": data["rtsp_url"]})
    return jsonify({"message": "RTSP URL saved"}), 201

@overlay_bp.route("/stream", methods=["GET"])
def get_stream_url():
    setting = stream_settings_collection.find_one()
    if not setting:
        return jsonify({"rtsp_url": ""}), 200
    return jsonify(serialize_stream_settings(setting)), 200
