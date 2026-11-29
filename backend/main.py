from fastapi import FastAPI
from pydantic import BaseModel
from funciones import pago_quincenal,valor_por_hora,cargos_por_hora,clasificar_horas_turno
from fastapi.middleware.cors import CORSMiddleware

# Importamos las librerias que necesitamos en este caso fastapi y pydantic y ademas, las funciones dpnde definimos la logica

app = FastAPI(
    title = "Calculadora de nomina BPO",
    version= "1.0",
    description= ("Calculadora de nomina quincenal adaptada al Codigo sustantivo del trabajo")

)

# Aqui abajo se definen los puertos de origen que tienen permitido conectarse con el servidor
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials= True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Inicializamos FastAPI a traves de app

class SolicitudDatosNomina(BaseModel):
    salario_base: float
    fecha_inicio: str
    fecha_fin: str
    hora_inicio: str
    hora_salida: str
    dias_descanso: list[str] = []
    dias_ausencia: list[str] = []

# Redactamos el modelo base para recibir informacion
# El esquema es un contrato de datos que valida los datos y los transforma en el tipo de datos que necesitmaos

@app.post("/calcular-nomina")
def calcular_nomina(datos:SolicitudDatosNomina):
    calculo = pago_quincenal(**datos.model_dump())
    return calculo


#Creamos una ruta tipo post que activamos con @app.post
#Definimos una funcion que recibe de parametro el modelo que creamos en el paso anterior, la clase molde
#Dentro de la funcion llamamos a una de nuestras funciones principales y pasamos el parametro definido (datos)
# model.dump() es un metodo que transforma el objto en un diccionario python, las ** lo desempaqueta
