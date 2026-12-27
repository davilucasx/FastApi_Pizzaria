from fastapi import APIRouter

auth_routers = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@auth_routers.get("/")
async def Listar_Pedidos():
    return {"message": "Lista de pedidos"}