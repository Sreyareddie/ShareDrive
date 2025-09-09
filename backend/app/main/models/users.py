from datetime import datetime, timezone
from manage import db


class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    full_name = db.Column(db.String(60), nullable=False)
    email = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)  # hashed password
    is_deleted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    vehicles = db.relationship('Vehicle', back_populates='owner')
    drives = db.relationship('Ride', back_populates='driver')
    bookings = db.relationship('Booking', back_populates='passenger')
    rides_joined = db.relationship('RidePassenger', back_populates='user')

    def to_dict(self, include_relationships=False):
        data = {
            "id": self.id,
            "full_name": self.full_name,
            "email": self.email,
            "is_deleted": self.is_deleted,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

        if include_relationships:
            data['vehicles'] = [v.to_dict() for v in self.vehicles] if self.vehicles else []
            data['drives'] = [r.to_dict() for r in self.drives] if self.drives else []
            data['bookings'] = [b.to_dict() for b in self.bookings] if self.bookings else []
            data['rides_joined'] = [rp.to_dict() for rp in self.rides_joined] if self.rides_joined else []

        return data