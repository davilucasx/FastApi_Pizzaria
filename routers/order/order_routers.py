from fastapi import APIRouter

order_routers = APIRouter(
    prefix="/order",
    tags=["order"]
)

@order_routers.get("/")
async def Listar_Pedidos():
    return {"message": "Lista de pedidos"}