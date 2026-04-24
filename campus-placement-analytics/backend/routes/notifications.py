from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.models import Notification, db
from schemas.schemas import NotificationSchema

notifications_bp = Blueprint('notifications', __name__)
notification_schema = NotificationSchema()
notifications_schema = NotificationSchema(many=True)

@notifications_bp.route('/', methods=['GET'])
@jwt_required()
def get_notifications():
    user_id = get_jwt_identity()
    notifs = Notification.query.filter_by(user_id=user_id).order_by(Notification.created_at.desc()).all()
    return jsonify(notifications_schema.dump(notifs)), 200

@notifications_bp.route('/<int:id>/read', methods=['PUT'])
@jwt_required()
def mark_read(id):
    user_id = get_jwt_identity()
    notif = Notification.query.get(id)
    if not notif or notif.user_id != user_id:
        return jsonify({"message": "Not found"}), 404
    notif.is_read = True
    db.session.commit()
    return jsonify(notification_schema.dump(notif)), 200
