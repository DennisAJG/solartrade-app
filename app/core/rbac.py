from fastapi import Depends, HTTPException, status
from app.modules.auth.deps import get_current_user
from app.modules.auth.models import User

def require_roles(*allowed_roles: str):
    def _role_checker(user: User = Depends(get_current_user)) -> User:
        if user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
        return user
    return _role_checker

# Helpers prontos (opcional)
require_buyer = require_roles("buyer")
require_seller = require_roles("seller")
require_admin = require_roles("admin")
