from dependency_injector import containers, providers
from infrastructure.database import AsyncSessionLocal
from infrastructure.repositories import SQLiteUserRepository
from application.services import UserService

# presentation/containers.py
from dependency_injector import containers, providers
from infrastructure.database import AsyncSessionLocal

# Import our new Post classes
from infrastructure.repositories import SQLiteUserRepository, SQLitePostRepository
from application.services import UserService, PostService

class Container(containers.DeclarativeContainer):
    """
    This container wires our whole app together. If we ever want to switch
    from SQLite to PostgreSQL, we ONLY change the repository link here!
    """
    wiring_config = containers.WiringConfiguration(modules=["main"])

    # 1. Provide the database session
    db_session = providers.Resource(AsyncSessionLocal)

    # 2. Inject the session into the Repository
    user_repository = providers.Factory(
        SQLiteUserRepository,
        session=db_session,
    )

    # 3. Inject the Repository into the Service
    user_service = providers.Factory(
        UserService,
        user_repo=user_repository,
    )

class Container(containers.DeclarativeContainer):
    # Notice we added "presentation.dependencies" to the wiring config!
    wiring_config = containers.WiringConfiguration(modules=["main", "presentation.dependencies"])

    db_session = providers.Resource(AsyncSessionLocal)

    # User Injection
    user_repository = providers.Factory(SQLiteUserRepository, session=db_session)
    user_service = providers.Factory(UserService, user_repo=user_repository)

    # Post Injection
    post_repository = providers.Factory(SQLitePostRepository, session=db_session)
    post_service = providers.Factory(PostService, post_repo=post_repository)