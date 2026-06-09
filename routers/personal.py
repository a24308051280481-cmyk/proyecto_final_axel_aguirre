
#Desde Flask vamos a importar Blueprint, que sirve para imprimir nuestras rutas, render_template que las renderiza, request que
#pide datos y url for que une nuestras rutas.
from flask import Blueprint, render_template, request, redirect, url_for

# IMPORTANTE: Agregamos ObjectId para poder buscar y eliminar pacientes por su ID único de MongoDB
from bson.objectid import ObjectId

#SIEMPRE tenemos que llamar a la conexion con MongoDB. 
from database import db


personal_bp = Blueprint('personal', __name__)
#Este es el nombre de la coleccion dentro de la base de datos. 
col = db['informacion_personal']

#Aqui hacemos la primera ruta, todo lo que tenga arroba al principio es una ruta. 
@personal_bp.route("/")
#Esta es una funcion que nos ayudara a imprimir nuestros registros, es por ello que nos regresa un renderizado de nuestros registros. 
def ver_personal():
    lista = list(col.find())
    return render_template('personal.html', personal=lista)

#Ahora vamos a renderizar nuestro formulario mediante esta ruta, y esta funcion. 
#Los nombres de las rutas son importantes porque las necesitamos para llamarlas despues. 
@personal_bp.route("/nueva")
def formulario():
    return render_template('per.html')
    #Aqui se llama al formulario, que esta dentro de otro archivo HTML. 


#Esta es nuestra ruta para guardar nuevos registros. 
#POST siempre significa agregado, o integrar a algo. 

@personal_bp.route("/guardar", methods=["POST"])
#Esta es la funcion donde vamos a almacenar los datos.
#Yo tengo este revoltijo raro para que los IDS de los empleados, citas o pacientes sean automaticos dependiendo del numero de registros previos.
def guardar():
    ultimo = col.find_one(sort=[("id_paciente", -1)])
    nuevo_id = (ultimo["id_paciente"] + 1) if ultimo else 1
    #Estos son los requerimientos de mis registros, que los vamos a insertar en la coleccion. 
    col.insert_one({
    "id_paciente":                     nuevo_id,
    "nombre":                          request.form.get("nombre"),
    "sexo":                            request.form.get("sexo"),
    "fecha_nac":                       request.form.get("fecha_nac"),
    "direccion":                       request.form.get("direccion"),
    "telefono":                        request.form.get("telefono"),
    "tipo de sangre":                  request.form.get("tipo de sangre"),
    "correo":                          request.form.get("correo"),
    "RFC":                             request.form.get("RFC"),
    "alergias":                        request.form.get("alergias"),
    "enfermedades cronicas":           request.form.get("enfermedades cronicas"),
    "cirugias previas":                request.form.get("cirugias previas"),
    "medicamentos usados actualmente": request.form.get("medicamentos usados actualmente"),
    "habitos":                         request.form.get("habitos"),
    "telefono de emergencia":          request.form.get("telefono de emergencia"),
    "parentesco":                      request.form.get("parentesco"),
    "aseguradora":                     request.form.get("aseguradora"),
    "fecha_de_ingreso":                request.form.get("fecha_de_ingreso"),
    "doctor acargo":                   request.form.get("doctor acargo")
})
    return redirect(url_for('personal.ver_personal'))
    #Y finalmente nos redirije a la pagina principal donde estan almacenadas todas las citas.


# ==========================================
# NUEVAS RUTAS PARA ELIMINAR Y ACTUALIZAR
# ==========================================

# 1. RUTA PARA ELIMINAR UN PACIENTE
@personal_bp.route('/eliminar/<id>')
def eliminar_paciente(id):
    # Buscamos por su _id unico en MongoDB y lo borramos
    col.delete_one({"_id": ObjectId(id)})
    return redirect(url_for('personal.ver_personal'))


# 2. RUTA PARA MOSTRAR EL FORMULARIO DE EDICION
@personal_bp.route('/editar/<id>')
def editar_paciente(id):
    # Buscamos los datos actuales del paciente usando su _id
    paciente_encontrado = col.find_one({"_id": ObjectId(id)})
    # Renderizamos un formulario especial pasandole los datos del paciente
    return render_template('editar_personal.html', paciente=paciente_encontrado)


# 3. RUTA PARA GUARDAR LOS CAMBIOS EDITADOS
@personal_bp.route('/actualizar/<id>', methods=['POST'])
def actualizar_paciente(id):
    # Recolectamos los nuevos datos ingresados en el formulario de edicion
    datos_actualizados = {
        # Mantendremos el ID automatico intacto para no romper tu "revoltijo"
        "id_paciente": int(request.form.get("id_paciente")), 
        "nombre": request.form.get("nombre"),
        "sexo": request.form.get("sexo"),
        "fecha_nac": request.form.get("fecha_nac"),
        "direccion": request.form.get("direccion"),
        "telefono": request.form.get("telefono"),
        "tipo de sangre": request.form.get("tipo de sangre"),
        "correo": request.form.get("correo"),
        "RFC": request.form.get("RFC"),
        "alergias": request.form.get("alergias"),
        "enfermedades cronicas": request.form.get("enfermedades cronicas"),
        "cirugias previas": request.form.get("cirugias previas"),
        "medicamentos usados actualmente": request.form.get("medicamentos usados actualmente"),
        "habitos": request.form.get("habitos"),
        "telefono de emergencia": request.form.get("telefono de emergencia"),
        "parentesco": request.form.get("parentesco"),
        "aseguradora": request.form.get("aseguradora"),
        "fecha_de_ingreso": request.form.get("fecha_de_ingreso"),
        "doctor acargo": request.form.get("doctor acargo")
    }
    
    # Modificamos el registro usando su _id con el operador $set de MongoDB
    col.update_one({"_id": ObjectId(id)}, {"$set": datos_actualizados})
    return redirect(url_for('personal.ver_personal'))