from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Routers
from Backend.routers import productos, ventas, reportes

# Crear la aplicación
app = FastAPI(
    title="API Almacén Familiar",
    description="Sistema de gestión de productos, ventas y reportes para el negocio familiar",
    version="1.0.0",
)

# Permitir solicitudes desde el frontend (por ejemplo, Vite o React)
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        # dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],          # permitir todos los métodos (GET, POST, PUT, DELETE)
    allow_headers=["*"],          # permitir todos los encabezados
)

# Incluir routers
app.include_router(productos.router)
app.include_router(ventas.router)
app.include_router(reportes.router)

# Ruta raíz de prueba
@app.get("/")
def root():
    return {"message": "🚀 API del Almacén Familiar en ejecución correctamente"}
