from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Account(db.Model):
    """
    Account model represents a single account record.
    """

    __tablename__ = "accounts"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False)
    email = db.Column(db.String(128), nullable=False, unique=True)
    address = db.Column(db.String(256), nullable=False)
    phone_number = db.Column(db.String(32))
    date_joined = db.Column(db.Date, nullable=False)

    def create(self):
        """Create a new account."""
        db.session.add(self)
        db.session.commit()

    def update(self):
        """Update an existing account."""
        db.session.commit()

    def delete(self):
        """Delete an account."""
        db.session.delete(self)
        db.session.commit()

    def to_dict(self):
        """Serialize model to dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "address": self.address,
            "phone_number": self.phone_number,
            "date_joined": self.date_joined.isoformat(),
        }

    @classmethod
    def find_by_id(cls, account_id):
        """Find account by ID."""
        return cls.query.get(account_id)

    @classmethod
    def find_all(cls):
        """Return all accounts."""
        return cls.query.all()
