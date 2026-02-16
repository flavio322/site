import os
from app import app, db
from app.models import User
import webbrowser
from threading import Timer

def open_browser():
    if not os.environ.get("WERKZEUG_RUN_MAIN"):
        webbrowser.open_new("http://127.0.0.1:5000")

with app.app_context():
    db.create_all()
    if not User.query.filter_by(username='admin').first():
        print("Criando usuário ADMIN padrão...")
        user = User(username='admin')
        user.set_password('admin123')
        db.session.add(user)
        db.session.commit()
        print("Admin criado: 'admin' / 'admin123'")

if __name__ == '__main__':
    Timer(1, open_browser).start()
    app.run(debug=True)
