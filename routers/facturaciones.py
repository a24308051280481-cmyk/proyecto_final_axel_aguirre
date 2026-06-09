# Desde Flask vamos a importar Blueprint, que sirve para imprimir nuestras rutas, render_template que las renderiza, request que
# pide datos y url_for que une nuestras rutas.
from flask import Blueprint, render_template, request, redirect, url_for
# Importamos ObjectId para poder buscar los registros de MongoDB por su identificador único
from bson.objectid import ObjectId
# SIEMPRE tenemos que llamar a la conexión con MongoDB. 
from database import db

facturaciones_bp = Blueprint('facturacion', __name__)
# Este es el nombre de la colección dentro de la base de datos. 
col = db['facturaciones']

# Aquí hacemos la primera ruta, todo lo que tenga arroba al principio es una ruta. 
@facturaciones_bp.route("/")
# Esta es una función que nos ayudará a imprimir nuestros registros, es por ello que nos regresa un renderizado de nuestros registros. 
def ver_facturaciones():
    lista = list(col.find())
    return render_template('facturaciones.html', facturaciones=lista)

# Ahora vamos a renderizar nuestro formulario mediante esta ruta, y esta función. 
@facturaciones_bp.route("/nueva")
def formulario():
    return render_template('fac.html')

# Esta es nuestra ruta para guardar nuevos registros. 
@facturaciones_bp.route("/guardar", methods=["POST"])
def guardar():
    col.insert_one({
        "metodo_pago":          request.form.get("metodo_pago"),
        "medicamento_recetado": request.form.get("medicamento_recetado"),
        "subtotal":             request.form.get("subtotal"),
        "iva":                  request.form.get("iva"),
        "total":                request.form.get("total")
    })
    return redirect(url_for('facturacion.ver_facturaciones'))

# =======================================================
# NUEVAS RUTAS CORREGIDAS PARA EDITAR Y ACTUALIZAR
# =======================================================

@facturaciones_bp.route("/editar/<id>")
def editar(id):
    # Buscamos en MongoDB la factura que coincida con el ObjectId de la URL
    factura_seleccionada = col.find_one({"_id": ObjectId(id)})
    # Enviamos esa información al archivo HTML de edición
    return render_template('editar_factura.html', factura=factura_seleccionada)

@facturaciones_bp.route("/actualizar/<id>", methods=["POST"])
def actualizar(id):
    # Modificamos el registro existente con los nuevos datos capturados en el formulario
    col.update_one(
        {"_id": ObjectId(id)},
        {"$set": {
            "metodo_pago":          request.form.get("metodo_pago"),
            "medicamento_recetado": request.form.get("medicamento_recetado"),
            "subtotal":             request.form.get("subtotal"),
            "iva":                  request.form.get("iva"),
            "total":                request.form.get("total")
        }}
    )
    # Al terminar, nos regresa automáticamente a la tabla principal
    return redirect(url_for('facturacion.ver_facturaciones'))

@facturaciones_bp.route("/eliminar/<id>")
def eliminar(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('facturacion.ver_facturaciones'))