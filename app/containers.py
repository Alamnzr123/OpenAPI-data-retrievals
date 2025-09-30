from dependency_injector import containers, providers
from app.db import get_session

class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(modules=["app.api.routes"])
    db_session = providers.Singleton(get_session)