from datetime import datetime,timezone
from manage import db

class Booking(db.Model):
    __tablename__ = 'bookings'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    ride_id = db.Column(db.Integer, db.ForeignKey('rides.id'))
    passenger_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    seats_booked = db.Column(db.Integer, nullable=False)
    is_deleted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    updated_at = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    ride = db.relationship('Ride', back_populates='bookings')
    passenger = db.relationship('User', back_populates='bookings')
    ride_passengers = db.relationship('RidePassenger', back_populates='booking')

    def to_dict(self):
        return {
            "id": self.id,
            "passenger_id": self.passenger_id,
            "ride_id": self.ride_id,
            "seats_booked": self.seats_booked,
            "status": self.status if hasattr(self, "status") else "confirmed",  # fallback
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "ride": {
                "id": self.ride.id if self.ride else None,
                "source": self.ride.source if self.ride else None,
                "destination": self.ride.destination if self.ride else None,
                "departure_time": self.ride.departure_time.isoformat() if self.ride and self.ride.departure_time else None,
                "available_seats": self.ride.available_seats if self.ride else None,
                "driver_name": self.ride.driver.full_name} 
                            if self.ride and self.ride.driver else None
            }
        
