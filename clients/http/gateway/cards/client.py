from clients.http.client import HTTPClient
from httpx import Response
from typing import TypedDict

class CreateVirtualCardRequestDict(TypedDict):
    """
    Структура данных для создания новой виртуальной карты.

    Attributes:
        userId: Идентификатор пользователя, которому выпускается виртуальная карта. Формат — строка, не пустая;
        accountId: Идентификатор счёта, к которому привязывается виртуальная карта. Формат — строка, не пустая;
    """
    userId: str
    accountId: str

class CreatePhysicalCardRequestDict(TypedDict):
    """
    Структура данных для создания новой физической карты.

    Attributes:
        userId: Идентификатор пользователя, которому выпускается физическая карта. Формат — строка, не пустая;
        accountId: Идентификатор счёта, к которому привязывается физическая карта. Формат — строка, не пустая;
    """
    userId: str
    accountId: str

class CardsGatewayHTTPClient(HTTPClient):
    """
    Клиент для взаимодействия с /api/v1/cards сервиса (сервис карт) http-gateway.
    """
    def issue_virtual_card_api(self, request: CreateVirtualCardRequestDict) -> Response:
        """
       Создание новой виртуальной карты.

       :param request: Словарь с данными новой виртуальной карты.
       :return: Ответ от сервера (объект httpx.Response).
       """
        return self.post("/api/v1/cards/issue-virtual-card", json=request)

    def issue_physical_card_api(self, request: CreatePhysicalCardRequestDict) -> Response:
        """
       Создание новой физической карты.

       :param request: Словарь с данными новой физической карты.
       :return: Ответ от сервера (объект httpx.Response).
       """
        return self.post("/api/v1/cards/issue-physical-card", json=request)
