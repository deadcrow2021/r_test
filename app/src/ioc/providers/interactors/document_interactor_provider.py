from dishka import provide, Provider, Scope

from src.application.interfaces.interactors.document_interactor import AddDocumentIntreractor
from src.application.interfaces.repositories.chroma_repository import IChromaRepository
from src.config import Config


class AddDocumentInteractorProvider(Provider):
    @provide(scope=Scope.REQUEST)
    def add_document_interactor(
        self,
        config: Config,
        chroma_repo: IChromaRepository,
    ) -> AddDocumentIntreractor:
        return AddDocumentIntreractor(
            config,
            chroma_repo,
        )
