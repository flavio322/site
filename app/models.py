from app import db, login
from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

@login.user_loader
def load_user(id):
    return User.query.get(int(id))

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True)
    password_hash = db.Column(db.String(128))

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Carro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    modelo = db.Column(db.String(100), nullable=False)
    marca = db.Column(db.String(50), nullable=False)
    ano = db.Column(db.Integer, nullable=False)
    preco = db.Column(db.Float, nullable=False)
    preco_promocional = db.Column(db.Float, nullable=True)
    km = db.Column(db.Integer, nullable=False)
    combustivel = db.Column(db.String(50))
    imagem = db.Column(db.String(200))
    destaque_tag = db.Column(db.String(50))
    vendido = db.Column(db.Boolean, default=False)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)

    def formatar_moeda(self, valor):
        if valor is None: return ""
        return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    def preco_formatado(self): return self.formatar_moeda(self.preco)
    def promocional_formatado(self): return self.formatar_moeda(self.preco_promocional)
    def km_formatado(self): return f"{self.km:,}".replace(",", ".")
    
    def desconto_porcentagem(self):
        if self.preco_promocional and self.preco > 0:
            return int(((self.preco - self.preco_promocional) / self.preco) * 100)
        return 0
