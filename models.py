from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Estado(db.Model):
    __tablename__ = 'estados'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    sigla = db.Column(db.String(2), nullable=False)
    regiao = db.Column(db.String(50), nullable=False)
    capital = db.Column(db.String(100))
    populacao = db.Column(db.Integer)

    def __repr__(self):
        return f'<Estado {self.nome}>'
