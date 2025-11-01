from fastapi import APIRouter, Depends, Request
from app.middleware.auth import verifyToken, requiredRole

router = APIRouter()


@router.get("/public")
async def public_route():
    return {
        "message": "Welcome! This route is public."
    }


@router.get("/protected")
async def protected_route(user: dict = Depends(verifyToken)):
    return {
        "message": "You are authenticated!",
        "user": user,
    }


@router.get("/editor")
async def editor_route(user: dict = Depends(requiredRole(["editor", "admin"]))):

    return {
        "message": "Editor access granted.",
        "user": user,
    }


@router.get("/admin")
async def admin_route(user: dict = Depends(requiredRole(["admin"]))):

    return {
        "message": "Admin access granted.",
        "user": user,
    }

