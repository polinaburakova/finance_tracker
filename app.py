from flask import Flask, render_template, request, redirect, url_for
from models import db, Transaction

app = Flask(__name__)

# Конфигурация базы данных SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Инициализация БД
db.init_app(app)

# Создание таблиц при первом запуске
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    # Получаем все транзакции из БД
    transactions = Transaction.query.order_by(Transaction.date.desc()).all()
    # Считаем общий баланс
    balance = sum(t.amount for t in transactions)
    return render_template('index.html', transactions=transactions, balance=balance)

@app.route('/add', methods=['POST'])
def add_transaction():
    # Получаем данные из формы
    title = request.form.get('title')
    amount = float(request.form.get('amount'))
    category = request.form.get('category')

    # Создаем объект модели и сохраняем
    new_transaction = Transaction(title=title, amount=amount, category=category)
    db.session.add(new_transaction)
    db.session.commit()
    
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete_transaction(id):
    transaction = Transaction.query.get_or_404(id)
    db.session.delete(transaction)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)