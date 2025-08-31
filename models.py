from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Notification(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    sent_time = db.Column(db.DateTime, default=db.func.current_timestamp())
    content = db.Column(db.Text)

    def __repr__(self):
        return f"<Notification {self.id}>"
