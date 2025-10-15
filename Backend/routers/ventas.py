from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List
from sqlalchemy import text
from sqlalchemy.orm import Session
from Backend.db import SessionLocal

router = APIRouter(prefix="/ventas", tags=["Ventas"])

# 🔹 Dependencia para obtener la sesión de base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 🔹 Modelo para los ítems dentro de una venta
class Item(BaseModel):
    producto_id: int
    cantidad: int
    precio_unitario: float

# 🔹 Modelo principal para crear una venta
class VentaIn(BaseModel):
    usuario_id: int
    forma_pago: str
    items: List[Item]

# 🔹 Crear una venta (inserta encabezado y detalle)
@router.post("/")
def crear_venta(data: VentaIn, db: Session = Depends(get_db)):
    try:
        # Calcular total
        total = sum(i.cantidad * i.precio_unitario for i in data.items)

        # Insertar encabezado y obtener ID
        venta_id = db.execute(text("""
            INSERT INTO VENTAS (UsuarioID, Total, FormaPago)
            OUTPUT INSERTED.VentaID
            VALUES (:u, :t, :f)
        """), {"u": data.usuario_id, "t": total, "f": data.forma_pago}).scalar_one()

        # Insertar detalle y actualizar stock
        for it in data.items:
            db.execute(text("""
                INSERT INTO DETALLE_VENTAS (VentaID, ProductoID, Cantidad, PrecioUnitario)
                VALUES (:v, :p, :c, :pu)
            """), {"v": venta_id, "p": it.producto_id, "c": it.cantidad, "pu": it.precio_unitario})

            # Descontar stock
            db.execute(text("""
                UPDATE PRODUCTOS SET Stock = Stock - :c WHERE ID = :p
            """), {"c": it.cantidad, "p": it.producto_id})

        db.commit()
        return {"venta_id": venta_id, "total": float(total)}

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error al registrar venta: {str(e)}")

# 🔹 Listar ventas existentes
@router.get("/")
def listar_ventas(db: Session = Depends(get_db)):
    try:
        rs = db.execute(text("""
            SELECT VentaID, Fecha, UsuarioID, Total, FormaPago
            FROM VENTAS
            ORDER BY VentaID DESC
        """))
        return [dict(r) for r in rs.mappings().all()]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
