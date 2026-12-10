"""Point d'entrée de l'API Clair'Eau.

    uvicorn app.main:app --reload          # http://localhost:8000/docs pour la doc interactive
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.routers import communes, health, restrictions, water

app = FastAPI(
    title="Clair'Eau API",
    version="0.1.0",
    description=(
        "L'eau de ma commune, en clair : qualité de l'eau du robinet, rivières, nappes et "
        "restrictions sécheresse, à partir des données publiques Hub'Eau et VigiEau."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.cors_origin],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(communes.router, prefix="/api/communes", tags=["communes"])
app.include_router(water.router, prefix="/api/communes", tags=["eau potable"])
app.include_router(restrictions.router, prefix="/api/communes", tags=["sécheresse"])
