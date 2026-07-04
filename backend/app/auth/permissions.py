# FastAPI
from fastapi import (
    Depends,
    HTTPException,
    status
)

# Current user dependency
from app.auth.dependencies import (
    get_current_user
)

from app.auth.dependencies import (
    get_current_user
)

# Vérifier rôle admin
def require_admin(
    current_user = Depends(get_current_user)
):

    if current_user.role != "admin":

        raise HTTPException(

            status_code=status.HTTP_403_FORBIDDEN,

            detail="Admin access required"
        )

    return current_user


# Vérifier analyste
def require_analyst(
    current_user = Depends(get_current_user)
):

    allowed_roles = [
        "admin",
        "analyst"
    ]

    if current_user.role not in allowed_roles:

        raise HTTPException(

            status_code=status.HTTP_403_FORBIDDEN,

            detail="Analyst access required"
        )

    return current_user

# =========================================================
# Admin OR Analyst permissions
# =========================================================
def require_admin_or_analyst(

    current_user=Depends(
        get_current_user
    )
):

    allowed_roles = [
        "admin",
        "analyst"
    ]

    if current_user.role not in allowed_roles:

        raise HTTPException(

            status_code=403,

            detail=(
                "Access forbidden"
            )
        )

    return current_user