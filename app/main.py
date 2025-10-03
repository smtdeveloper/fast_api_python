from fastapi import FastAPI
from .db import init_db
from .routers import categories, quests, tasks, completions

app = FastAPI(title="LifeXP API", version="0.1.0",
              description="Görevlerini tamamla, XP topla, hayatını level’la 🚀")

init_db()
app.include_router(categories.router)
app.include_router(quests.router)
app.include_router(tasks.router)
app.include_router(completions.router)
