from datetime import datetime, timezone
from manage import db


class Ride(db.Model):
    __tablename__ = 'rides'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    driver_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    vehicle_id = db.Column(db.Integer, db.ForeignKey('vehicles.id'))
    source = db.Column(db.String(50), nullable=False)
    destination = db.Column(db.String(50), nullable=False)
    departure_time = db.Column(db.DateTime, nullable=False)
    available_seats = db.Column(db.Integer, nullable=False)
    cost_per_seat = db.Column(db.Numeric(6, 2), nullable=False)
    is_deleted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    driver = db.relationship('User', back_populates='drives')
    vehicle = db.relationship('Vehicle')
    bookings = db.relationship('Booking', back_populates='ride')
    passengers = db.relationship('RidePassenger', back_populates='ride')

    def to_dict(self, include_relationships=False):
        data = {
            "id": self.id,
            "driver_id": self.driver_id,
            "vehicle_id": self.vehicle_id,
            "source": self.source,
            "destination": self.destination,
            "departure_time": self.departure_time.isoformat() if self.departure_time else None,
            "available_seats": self.available_seats,
            "cost_per_seat": float(self.cost_per_seat),
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

        if include_relationships:
            data['driver'] = self.driver.to_dict() if self.driver else None
            data['vehicle'] = self.vehicle.to_dict() if self.vehicle else None
            data['bookings'] = [b.to_dict() for b in self.bookings] if self.bookings else []
            data['passengers'] = [rp.to_dict() for rp in self.passengers] if self.passengers else []

        return data