import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from app.main import app 
from app.database import Base, get_db

# PENTING: Import semua model di sini agar metadata SQLAlchemy mendaftarkannya
from app.models import User, Item 

# Konfigurasi SQLite In-Memory dengan StaticPool untuk memastikan semua koneksi
# menggunakan database in-memory yang sama (tidak membuat database baru untuk setiap koneksi)
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,  # PENTING: Pastikan semua koneksi pakai database in-memory yang sama
)

@pytest.fixture(scope="function")
def db():
    """Fixture untuk membuat database session testing dengan tabel yang sudah dibuat"""
    # Pastikan semua tabel dikontrol oleh Base metadata yang sama
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    # Verifikasi bahwa tabel sudah dibuat
    inspector = inspect(engine)
    existing_tables = inspector.get_table_names()
    print(f"Created tables: {existing_tables}")
    
    # Buat sessionmaker baru untuk test
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = TestingSessionLocal()
    
    yield session
    
    # Cleanup
    session.rollback()
    session.close()
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client(db):
    """Fixture untuk membuat TestClient dengan database override"""
    # Override dependency database agar menggunakan db testing
    def override_get_db():
        """Yield session dari test"""
        try:
            yield db
        finally:
            db.rollback()
    
    app.dependency_overrides[get_db] = override_get_db
    
    with TestClient(app) as test_client:
        yield test_client
    
    # Bersihkan override setelah test selesai
    app.dependency_overrides.clear()