from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Transaction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)  # Название операции
    amount = db.Column(db.Float, nullable=False)     # Сумма (плюс для дохода, минус для расхода)
    category = db.Column(db.String(50), nullable=False) # Категория
    date = db.Column(db.DateTime, default=datetime.utcnow) # Дата

    def __repr__(self):
        return f'<Transaction {self.title}>'