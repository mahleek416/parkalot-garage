from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routers import garages, vehicles, spaces, reservations

app = FastAPI(title="Parkalot API", version="0.1.0")

# Frontend (Vite) runs on 5173
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok", "message": "Parkalot API running"}

# ✅ Register routers (these make endpoints appear in /docs)
app.include_router(garages.router, prefix="/garages", tags=["Garages"])
app.include_router(vehicles.router, prefix="/vehicles", tags=["Vehicles"])
app.include_router(spaces.router, prefix="/spaces", tags=["Spaces"])
app.include_router(reservations.router, prefix="/reservations", tags=["Reservations"])