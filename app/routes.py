import os
from flask import render_template, flash, redirect, url_for, request
from werkzeug.utils import secure_filename
from app import app, db
from app.models import Carro, User
from flask_login import current_user, login_user, logout_user, login_required

ALLOWED_EXTENSIONS = {
    'png', 'jpg', 'jpeg', 'gif', 'webp', 
    'bmp', 'tiff', 'tif', 'svg', 'ico',  
    'heic', 'heif', 'avif', 'jfif', 'pjpeg', 'pjp' 
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def home():
    # Na home mostra apenas os 8 últimos (destaques)
    carros = Carro.query.filter_by(vendido=False).order_by(Carro.data_cadastro.desc()).limit(8).all()
    return render_template('index.html', carros=carros)

@app.route('/estoque')
def estoque():
    # Página dedicada com todos os carros
    carros = Carro.query.filter_by(vendido=False).order_by(Carro.data_cadastro.desc()).all()
    return render_template('estoque.html', carros=carros)

@app.route('/quem-somos')
def quem_somos():
    return render_template('quem_somos.html')

@app.route('/contato')
def contato():
    return render_template('contato.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated: return redirect(url_for('admin'))
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username']).first()
        if user is None or not user.check_password(request.form['password']):
            flash('Dados inválidos.', 'error')
            return redirect(url_for('login'))
        login_user(user)
        return redirect(url_for('admin'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/admin')
@login_required
def admin():
    carros = Carro.query.all()
    return render_template('admin.html', carros=carros)

@app.route('/admin/add', methods=['POST'])
@login_required
def add_car():
    if 'foto' not in request.files:
        flash('Nenhuma imagem selecionada', 'error')
        return redirect(url_for('admin'))
    
    file = request.files['foto']
    filename = ''
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
    elif file and file.filename != '':
        flash('Formato de arquivo exótico, mas salvamos mesmo assim!', 'warning')
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
    else:
        filename = 'default_car.jpg'

    valor_promocional = request.form.get('preco_promocional')
    preco_promocional = float(valor_promocional) if valor_promocional else None

    novo_carro = Carro(
        marca=request.form['marca'],
        modelo=request.form['modelo'],
        ano=int(request.form['ano']),
        preco=float(request.form['preco']),
        preco_promocional=preco_promocional,
        km=int(request.form['km']),
        imagem=filename,
        destaque_tag=request.form['destaque'],
        combustivel=request.form['combustivel']
    )
    db.session.add(novo_carro)
    db.session.commit()
    flash('Carro adicionado!', 'success')
    return redirect(url_for('admin'))

@app.route('/admin/delete/<int:id>')
@login_required
def delete_car(id):
    carro = Carro.query.get(id)
    if carro:
        db.session.delete(carro)
        db.session.commit()
    return redirect(url_for('admin'))
