from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.material import Material, MaterialCreate, MaterialUpdate
from app.crud import material as crud_material

router = APIRouter()

@router.post("/", response_model=Material)
def create_material(material: MaterialCreate, db: Session = Depends(get_db)):
    return crud_material.create_material(db=db, material=material)

@router.get("/", response_model=List[Material])
def read_materials(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud_material.get_materials(db, skip=skip, limit=limit)

@router.get("/{material_id}", response_model=Material)
def read_material(material_id: int, db: Session = Depends(get_db)):
    db_material = crud_material.get_material(db, material_id=material_id)
    if db_material is None:
        raise HTTPException(status_code=404, detail="Material not found")
    return db_material

@router.put("/{material_id}", response_model=Material)
def update_material(material_id: int, material: MaterialUpdate, db: Session = Depends(get_db)):
    db_material = crud_material.update_material(db, material_id=material_id, material=material)
    if db_material is None:
        raise HTTPException(status_code=404, detail="Material not found")
    return db_material

@router.delete("/{material_id}", response_model=Material)
def delete_material(material_id: int, db: Session = Depends(get_db)):
    db_material = crud_material.delete_material(db, material_id=material_id)
    if db_material is None:
        raise HTTPException(status_code=404, detail="Material not found")
    return db_material
