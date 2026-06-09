from flask import Blueprint, render_template, request, redirect, url_for
from bson.objectid import ObjectId
from database import db

motivo_ingreso_bp = Blueprint('ingreso', __name__)
col = db['motivo_ingreso']

@motivo_ingreso_bp.route("/")
def ver_ingresos():
    lista = list(col.find())
    # CAMBIO CRUCIAL: Pasamos 'motivo_ingreso' para que coincida con tu ciclo HTML
    return render_template('motivo_ingreso.html', motivo_ingreso=lista)

@motivo_ingreso_bp.route("/nueva")
def formulario():
    return render_template('ingreso.html') 

@motivo_ingreso_bp.route("/guardar", methods=["POST"])
def guardar():
    # Guardamos usando los nombres exactos de tus inputs en el HTML
    col.insert_one({
        "motivo_ingreso":            request.form.get("motivo_ingreso"),
        "nivel_dolor":                request.form.get("nivel_dolor"),
        "operaciones_anteriores":     request.form.get("operaciones_anteriores"),
        "complicaciones_previas":     request.form.get("complicaciones_previas"),
        "ubicacion_cama":             request.form.get("ubicacion_cama"),
        "fecha_de_ingreso":           request.form.get("fecha_de_ingreso")
    })
    return redirect(url_for('ingreso.ver_ingresos'))

@motivo_ingreso_bp.route("/editar/<id>")
def editar(id):
    ingreso_seleccionado = col.find_one({"_id": ObjectId(id)})
    return render_template('editar_ingreso.html', ingreso=ingreso_seleccionado)

@motivo_ingreso_bp.route("/actualizar/<id>", methods=["POST"])
def actualizar(id):
    col.update_one(
        {"_id": ObjectId(id)},
        {"$set": {
            "motivo_ingreso":            request.form.get("motivo_ingreso"),
            "nivel_dolor":                request.form.get("nivel_dolor"),
            "operaciones_anteriores":     request.form.get("operaciones_anteriores"),
            "complicaciones_previas":     request.form.get("complicaciones_previas"),
            "ubicacion_cama":             request.form.get("ubicacion_cama"),
            "fecha_de_ingreso":           request.form.get("fecha_de_ingreso")
        }}
    )
    return redirect(url_for('ingreso.ver_ingresos'))

@motivo_ingreso_bp.route("/eliminar/<id>")
def eliminar(id):
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('ingreso.ver_ingresos'))