from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        
    allow_credentials=True,
    allow_methods=["*"],        
    allow_headers=["*"],        
)

# Tipo de cambio fijo
TIPO_CAMBIO = 7.80
# Endpoint: Quetzales -> Dólares
@app.get("/convertir/{quetzales}")
def convertir(quetzales: float):

    dolares = quetzales / TIPO_CAMBIO

    return {
        "quetzales": quetzales,
        "dolares": round(dolares, 2)
    }
# Nuevo Endpoint: Dólares -> Quetzales
@app.get("/convertir/usd_a_gtq/{dolares}")
def convertir_a_quetzales(dolares: float):
    
    # Para pasar de dólares a quetzales, se multiplica
    quetzales = dolares * TIPO_CAMBIO
    
    return {
        "dolares": dolares,
        "quetzales": round(quetzales, 2)
    }
