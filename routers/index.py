from flask import Blueprint, render_template
from database import db

index_bp = Blueprint('index', __name__)

@index_bp.route("/")
def dashboard():
    total_personal = db['personal'].count_documents({})
    total_motivo_ingreso  = db['motivo_ingreso'].count_documents({})
    total_facturaciones     = db['facturaciones'].count_documents({})
    return render_template('index.html',
        total_personal=total_personal,
        total_motivo_ingreso=total_motivo_ingreso,
        total_facturaciones=total_facturaciones
    )