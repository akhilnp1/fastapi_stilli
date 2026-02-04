from fastapi import APIRouter

from app.api.v1.auth.routes import router as auth_router
from app.api.v1.users.routes import router as user_router
from app.api.v1.drivers.routes import router as driver_router
from app.api.v1.rides.routes import router as rides_router
from app.api.v1.payments.routes import router as payment_router
from app.api.v1.notifications.routes import router as notification_router
from app.api.v1.admin.routes import router as admin_router

# ✅ NO PREFIX HERE
api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(user_router)
api_router.include_router(driver_router)
api_router.include_router(rides_router)
api_router.include_router(payment_router)
api_router.include_router(notification_router)
api_router.include_router(admin_router)
