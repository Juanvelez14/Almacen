from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Optional
from sqlalchemy import text
from sqlalchemy.orm import Session
from Backend.db import SessionLocal  # ✅ Import absoluto

router = APIRouter(prefix="/productos", tags=["Productos"])

# 🔹 Dependencia para obtener la sesión de base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🔹 Modelo para crear un producto
class ProductoIn(BaseModel):
    nombre: str = Field(..., max_length=50)
    precio: float = Field(..., ge=0)
    stock: int = Field(0, ge=0)


# 🔹 Modelo para mostrar un producto
class ProductoOut(BaseModel):
    id: int
    nombre: str
    precio: float
    stock: int


# 🔹 Obtener todos los productos
@router.get("/", response_model=List[ProductoOut])
def listar(db: Session = Depends(get_db)):
    rs = db.execute(text("""
        SELECT ID, Nombre AS nombre, Precio AS precio, Stock AS stock
        FROM PRODUCTOS
        ORDER BY ID DESC
    """))
    return [dict(r) for r in rs.mappings().all()]


# 🔹 Crear un producto
@router.post("/", response_model=ProductoOut, status_code=status.HTTP_201_CREATED)
def crear(data: ProductoIn, db: Session = Depends(get_db)):
    rs = db.execute(text("""
        INSERT INTO PRODUCTOS (Nombre, Precio, Stock)
        OUTPUT INSERTED.ID, INSERTED.Nombre AS nombre, INSERTED.Precio AS precio, INSERTED.Stock AS stock
        VALUES (:nombre, :precio, :stock)
    """), data.model_dump())
    db.commit()
    return dict(rs.mappings().first())


# 🔹 Modelo para actualizar un producto
class ProductoUpd(BaseModel):
    nombre: Optional[str] = Field(None, max_length=50)
    precio: Optional[float] = Field(None, ge=0)
    stock: Optional[int] = Field(None, ge=0)


# 🔹 Actualizar un producto existente
@router.put("/{id}")
def actualizar(id: int, data: ProductoUpd, db: Session = Depends(get_db)):
    campos, params = [], {"id": id}

    if data.nombre is not None:
        campos.append("Nombre = :nombre")
        params["nombre"] = data.nombre

    if data.precio is not None:
        campos.append("Precio = :precio")
        params["precio"] = data.precio

    if data.stock is not None:
        campos.append("Stock = :stock")
        params["stock"] = data.stock

    if not campos:
        raise HTTPException(status_code=400, detail="No hay campos a actualizar")

    res = db.execute(text(f"UPDATE PRODUCTOS SET {', '.join(campos)} WHERE ID = :id"), params)

    if res.rowcount == 0:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    db.commit()
    return {"ok": True}


# 🔹 Eliminar un producto
@router.delete("/{id}", status_code=204)
def borrar(id: int, db: Session = Depends(get_db)):
    res = db.execute(text("DELETE FROM PRODUCTOS WHERE ID = :id"), {"id": id})
    if res.rowcount == 0:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    db.commit()
