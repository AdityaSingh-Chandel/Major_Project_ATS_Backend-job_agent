# from fastapi import FastAPI
# from app.api.ats_routes import router

# app = FastAPI()

# app.include_router(router)


from fastapi import FastAPI

from app.api.ats_routes import router as ats_router
from app.api.ats_no_jd_routes import router as ats_no_jd_router

from app.api.agent_routes import router as agent_router



app = FastAPI()

app.include_router(ats_router)
app.include_router(ats_no_jd_router)

app.include_router(agent_router, prefix="/agent", tags=["Agent"])