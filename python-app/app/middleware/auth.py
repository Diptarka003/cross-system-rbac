from fastapi import Request, HTTPException, status
from app.firebase_admin import auth
from typing import List

async def verifyToken(req: Request):
    try:
        auth_header = req.headers.get("Authorization")

        if not auth_header or not auth_header.startswith("Bearer "):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Missing or invalid token"
            )

        token = auth_header.split(" ")[1]
        if not token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token not found"
            )

        decoded = auth.verify_id_token(token)
        return decoded

    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Token verification failed: {str(e)}"
        )


def requiredRole(allowedRoles: List[str]):
    async def roleChecker(req: Request):
        user = await verifyToken(req)
        role = user.get("role")

        if role not in allowedRoles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Forbidden: Insufficient role. Required: {', '.join(allowedRoles)}, Your role: {role}"
            )
        return user

    return roleChecker
