from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from Backend.db import SessionLocal

router = APIRouter(prefix="/reportes", tags=["Reportes"])

# 🔹 Dependencia para obtener la sesión de base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 🔹 Reporte de ventas diarias
@router.get("/ventas/diario")
def ventas_diario(db: Session = Depends(get_db)):
    try:
        rs = db.execute(text("SELECT * FROM v_resumen_ventas_diario ORDER BY Fecha DESC"))
        return [dict(r) for r in rs.mappings().all()]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 🔹 Reporte de ventas mensuales
@router.get("/ventas/mensual")
def ventas_mensual(db: Session = Depends(get_db)):
    try:
        rs = db.execute(text("SELECT * FROM v_resumen_ventas_mensual ORDER BY Anio DESC, Mes DESC"))
        return [dict(r) for r in rs.mappings().all()]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# 🔹 Reporte de productos más vendidos
@router.get("/productos/top")
def top_productos(db: Session = Depends(get_db)):
    try:
        rs = db.execute(text("SELECT * FROM v_top_productos"))
        data = [dict(r) for r in rs.mappings().all()]
        data.sort(key=lambda x: x.get("UnidadesVendidas", 0), reverse=True)
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
