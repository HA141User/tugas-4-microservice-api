from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from typing import List, Optional

from app.database import engine, Base, get_db
from app.models import User, Item

# Membuat tabel di database saat aplikasi dijalankan
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Tugas Microservice API", version="1.0.0")

# ==========================================
# 1. Pydantic Schemas (Validasi Data Input/Output)
# ==========================================
class UserCreate(BaseModel):
    username: str
    password: str
    role: str = "user"

class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

class ItemResponse(ItemCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

# ==========================================
# 2. Setup Autentikasi & RBAC Dependencies
# ==========================================
# Menggunakan skema OAuth2PasswordBearer
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    # Mengembalikan token akses yang disimulasikan dengan username
    user = db.query(User).filter(User.username == token).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Kredensial tidak valid",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user

def get_current_admin(current_user: User = Depends(get_current_user)):
    # Dependency injection tambahan get_current_admin untuk melindungi endpoint
    if current_user.role != "admin":
        # Menolak akses dan mengembalikan kode status HTTP 403 Forbidden jika peran hanya user
        raise HTTPException(status_code=403, detail="Akses Ditolak: Membutuhkan hak akses Admin")
    return current_user

# ==========================================
# 3. Endpoints Autentikasi
# ==========================================
@app.post("/auth/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    # Mendaftarkan pengguna baru dan memvalidasi duplikasi username
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username sudah terdaftar")
    
    # Password untuk simulasi (dalam produksi harus di-hash)
    fake_hashed_password = user.password + "_hashed" 
    
    new_user = User(username=user.username, hashed_password=fake_hashed_password, role=user.role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "Registrasi berhasil"}

@app.post("/auth/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Memverifikasi kredensial pengguna
    user = db.query(User).filter(User.username == form_data.username).first()
    fake_hashed_password = form_data.password + "_hashed"
    
    if not user or user.hashed_password != fake_hashed_password:
        raise HTTPException(status_code=401, detail="Username atau password salah")
    
    # Mengembalikan token akses yang disimulasikan dengan username
    return {"access_token": user.username, "token_type": "bearer"}

# ==========================================
# 4. Endpoints CRUD Items
# ==========================================
# Operasi lengkap dilindungi oleh autentikasi dan wajib menyertakan token

@app.post("/items/", response_model=ItemResponse)
def create_item(item: ItemCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Menambahkan item baru
    new_item = Item(**item.model_dump())
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@app.get("/items/", response_model=List[ItemResponse])
def read_items(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Membaca daftar semua item
    return db.query(Item).all()

@app.get("/items/{item_id}", response_model=ItemResponse)
def read_item(item_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Membaca detail satu item spesifik
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    return item

@app.put("/items/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, item_data: ItemCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Memperbarui data item
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    
    for key, value in item_data.model_dump().items():
        setattr(item, key, value)
        
    db.commit()
    db.refresh(item)
    return item

@app.delete("/items/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Menghapus item dari database
    item = db.query(Item).filter(Item.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item tidak ditemukan")
    
    db.delete(item)
    db.commit()
    return {"message": "Item berhasil dihapus"}

# ==========================================
# 5. Endpoint RBAC (Khusus Admin)
# ==========================================
@app.delete("/admin/system-logs")
def delete_system_logs(current_admin: User = Depends(get_current_admin)):
    # Endpoint khusus DELETE /admin/system-logs yang dilindungi
    return {"message": "System logs berhasil dihapus"}