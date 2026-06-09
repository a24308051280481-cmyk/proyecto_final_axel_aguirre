#Aqu vamos a importar Flask, igual se instala desde pip y la terminal. 
from flask import Flask
#Desde nuestro otro archivo, Database, vamos a importar el nombre de nuestra base de datos. 
from database import db

app = Flask(__name__)

#Vamos a crear una carpeta llamada "routes" donde vamos a almacenar los documentos.py de cada una de nuestras colecciones.
from routers.index import index_bp
from routers.personal import personal_bp
from routers.motivo_ingreso import motivo_ingreso_bp
from routers.facturaciones import facturaciones_bp

#Y vamos a registrarlas dentro del app que nos crea Flask. 
app.register_blueprint(index_bp)
app.register_blueprint(personal_bp, url_prefix='/personal')
app.register_blueprint(motivo_ingreso_bp, url_prefix='/motivo_ingreso')
app.register_blueprint(facturaciones_bp, url_prefix='/facturaciones')

if __name__ == "__main__":
    app.run(debug=True)