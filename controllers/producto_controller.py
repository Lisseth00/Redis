from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.producto import Producto

producto_bp = Blueprint('producto_bp', __name__, template_folder='../views/templates')

@producto_bp.route('/')
def index():
    productos = Producto.listar()
    return render_template('index.html', productos=productos)

@producto_bp.route('/agregar', methods=['GET', 'POST'])
def agregar():
    if request.method == 'POST':
        nombre = request.form['nombre']
        precio = float(request.form['precio'])
        cantidad = int(request.form['cantidad'])
        Producto.crear(nombre, precio, cantidad)
        flash('Producto agregado correctamente', 'success')
        return redirect(url_for('producto_bp.index'))
    return render_template('agregar.html')

@producto_bp.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    producto = Producto.obtener(id)
    if not producto:
        flash('Producto no encontrado', 'danger')
        return redirect(url_for('producto_bp.index'))

    if request.method == 'POST':
        nombre = request.form['nombre']
        precio = float(request.form['precio'])
        cantidad = int(request.form['cantidad'])
        Producto.actualizar(id, nombre, precio, cantidad)
        flash('Producto actualizado correctamente', 'success')
        return redirect(url_for('producto_bp.index'))

    return render_template('editar.html', producto=producto)

@producto_bp.route('/eliminar/<int:id>')
def eliminar(id):
    if Producto.eliminar(id):
        flash('Producto eliminado correctamente', 'success')
    else:
        flash('Error al eliminar', 'danger')
    return redirect(url_for('producto_bp.index'))
