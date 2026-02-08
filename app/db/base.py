# Import all models here for Alembic to detect them
from app.db.session import Base
from app.models.role import Role
from app.models.personnel import Personnel

# Export Base for use in other modules
__all__ = ["Base"]