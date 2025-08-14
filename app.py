from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import requests
import os

app = Flask(__name__)

# Garante que a pasta 'instance' exista
os.makedirs(os.path.join(app.instance_path), exist_ok=True)

# Ajuste no caminho do banco para a pasta 'instance'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(app.instance_path, 'estados.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Modelo
class Estado(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    sigla = db.Column(db.String(2), nullable=False)
    regiao = db.Column(db.String(50), nullable=False)
    capital = db.Column(db.String(100), nullable=False, default='N/A')
    populacao = db.Column(db.Integer, nullable=False, default=0)

@app.route('/')
def index():
    estados = Estado.query.all()
    return render_template('index.html', estados=estados)

@app.route('/importar')
def importar():
    url = "https://servicodados.ibge.gov.br/api/v1/localidades/estados"
    response = requests.get(url)
    dados = response.json()

    for item in dados:
        existente = Estado.query.filter_by(sigla=item['sigla']).first()
        if not existente:
            estado = Estado(
                nome=item['nome'],
                sigla=item['sigla'],
                regiao=item['regiao']['nome'],
                capital='N/A',
                populacao=0
            )
            db.session.add(estado)

    db.session.commit()
    return {"mensagem": "Parabéns, importado com sucesso", "total": len(dados)}

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar_estado(id):
    estado = Estado.query.get_or_404(id)
    
    if request.method == 'POST':
        estado.nome = request.form['nome']
        estado.sigla = request.form['sigla']
        estado.regiao = request.form['regiao']
        estado.capital = request.form['capital']
        estado.populacao = request.form['populacao']
        
        db.session.commit()
        return redirect(url_for('index'))
    
    return render_template('editar.html', estado=estado)

@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar_estado():
    if request.method == 'POST':
        novo_estado = Estado(
            nome=request.form['nome'],
            sigla=request.form['sigla'],
            regiao=request.form['regiao'],
            capital=request.form['capital'],
            populacao=request.form['populacao']
        )
        db.session.add(novo_estado)
        db.session.commit()
        return redirect(url_for('index'))
    
    return render_template('cadastrar.html')

if __name__ == '__main__':
    app.run(debug=True)
