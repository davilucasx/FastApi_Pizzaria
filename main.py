from fastapi import FastAPI
from routers.auth.auth_routers import auth_routers
from routers.order.order_routers import order_routers
# /
app = FastAPI()
app.include_router(auth_routers)
app.include_router(order_routers)

