from datetime import datetime, timezone
from manage import db

class RidePassenger(db.Model):
    __tablename__ = 'ride_passengers'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    ride_id = db.Column(db.Integer, db.ForeignKey('rides.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    booking_id = db.Column(db.Integer, db.ForeignKey('bookings.id'))
    is_deleted = db.Column(db.Boolean, default=False)
    joined_at = db.Column(db.DateTime, default=datetime.now(timezone.utc))

    ride = db.relationship('Ride', back_populates='passengers')
    user = db.relationship('User', back_populates='rides_joined')
    booking = db.relationship('Booking', back_populates='ride_passengers')

    __table_args__ = (
        db.UniqueConstraint('ride_id', 'user_id', 'booking_id', name='unique_passenger_per_booking'),
    )
    def to_dict(self):
        return {
            "id": self.id,
            "ride_id": self.ride_id,
            "user_name": self.user.full_name,
            "booking_id": self.booking_id,
            "is_deleted": self.is_deleted,
            "joined_at": self.joined_at.isoformat() if self.joined_at else None
        }