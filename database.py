from pymongo import MongoClient
import certifi

# Agregas ", tlsCAFile=certifi.where()" justo antes de cerrar el paréntesis del MongoClient
client = MongoClient("mongodb+srv://Vitaliv:vitaliv128@zdainwd.mongodb.net/?appName=Cluster0", tlsCAFile=certifi.where())

db = client['vitaliv_hospital_aoao']