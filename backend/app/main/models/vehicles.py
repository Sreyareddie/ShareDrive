from datetime import datetime, timezone
from manage import db

class Vehicle(db.Model):
    __tablename__ = 'vehicles'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    model = db.Column(db.String(50))
    license_plate = db.Column(db.String(20), unique=True)
    capacity = db.Column(db.Integer, nullable=False)
    is_deleted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))

    owner = db.relationship('User', back_populates='vehicles')
    rides = db.relationship('Ride', back_populates='vehicle')

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "model": self.model,
            "license_plate": self.license_plate,
            "capacity": self.capacity,  
            "is_deleted": self.is_deleted,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "owner": {
                "id": self.owner.id,
                "full_name": self.owner.full_name,
                "email": self.owner.email
            } if self.owner else None,
            "rides": [
                {
                    "id": ride.id,
                }
                for ride in self.rides if not ride.is_deleted
            ]
        }