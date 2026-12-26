from httpx import Response, QueryParams
from typing import TypedDict
from clients.http.client import HTTPClient
from clients.http.gateway.client import build_gateway_http_client


class OperationDict(TypedDict):
    """
    Структура данных для получения информации об операции.
    """
    id: str
    type: str
    status: str
    amount: float
    cardId: str
    category: str
    createdAt: str
    accountId: str

class OperationReceiptDict(TypedDict):
    """
    Структура данных для получения информации по чеку
    """
    url: str
    document: str

class OperationsSummaryDict(TypedDict):
    """
    Структура данных для статистики по операциям
    """
    spentAmount: float
    receivedAmount: float
    cashbackAmount: float

class GetOperationsResponseDict(TypedDict):
    """
    Структура данных для получения ответа по операциям
    """
    operations: list[OperationDict]

class GetOperationsSummaryResponseDict(TypedDict):
    """
    Структура данных для получения ответа о статистике по операциям
    """
    summary: list[OperationsSummaryDict]


class GetOperationsQueryDict(TypedDict):
    """
    Структура данных для получения информации об операции (с query-параметрами). Базовый класс.
    """
    accountId: str

class MakeOperationRequestDict(TypedDict):
    """
   Структура данных для создания операции (с json-параметрами). Базовый класс.
   """
    status: str
    amount: float
    cardId: str
    accountId: str


class GetOperationsSummaryQueryDict(GetOperationsQueryDict):
    """
    Структура данных для получения статистики по операциям для определенного счета.
    """
    pass

class MakeFeeOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции комиссии для определенного счета.
    """
    pass

class MakeTopUpOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции пополнения для определенного счета.
    """
    pass

class MakeCashbackOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции кэшбека для определенного счета.
    """
    pass

class MakeTransferOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции перевода для определенного счета.
    """
    pass

class MakePurchaseOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции покупки для определенного счета.
    """
    category: str

class MakeBillPaymentOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции оплаты по счету для определенного счета.
    """
    pass

class MakeCashWithrawalOperationRequestDict(MakeOperationRequestDict):
    """
    Структура данных для создания операции снятия наличных денег для определенного счета.
    """
    pass


class OperationsGatewayHTTPClient(HTTPClient):
    def get_operation_api(self, operation_id: str) -> Response:
        """
        Получение информации об операции по operation_id

        :param operation_id: Идентификатор операции
        :return: Объект httpx.Response с данными об операции.
        """
        return self.get(f"/api/v1/operations/{operation_id}")

    def get_operation_receipt_api(self, operation_id: str) -> Response:
        """
        Получение чека по операции по operation_id

        :param operation_id: Идентификатор операции
        :return: Объект httpx.Response с чеком об операции.
        """
        return self.get(f"/api/v1/operations/operation-receipt/{operation_id}")

    def get_operations_api(self, query: GetOperationsQueryDict) -> Response:
        """
        Получение списка операций для определенного счета

        :param query: Словарь с параметрами запроса
        :return: Объект httpx.Response со списком операций.
        """
        return self.get("/api/v1/operations", params=QueryParams(**query))

    def get_operations_summary_api(self, query: GetOperationsSummaryQueryDict) -> Response:
        """
        Получение статистики по операциям для определенного счета

        :param query: Словарь с параметрами запроса
        :return: Объект httpx.Response со статистикой по операциям.
        """
        return self.get("/api/v1/operations/operations-summary", params=QueryParams(**query))

    def make_fee_operation_api(self, request: MakeFeeOperationRequestDict) -> Response:
        """
        Создание операции комиссии

        :param request: Словарь с данными счета
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post("/api/v1/operations/make-fee-operation", json=request)

    def make_top_up_operation_api(self, request: MakeTopUpOperationRequestDict) -> Response:
        """
        Создание операции пополнения

        :param request: Словарь с данными счета
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post("/api/v1/operations/make-top-up-operation", json=request)

    def make_cashback_operation_api(self, request: MakeCashbackOperationRequestDict) -> Response:
        """
        Создание операции кэшбека

        :param request: Словарь с данными счета
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post("/api/v1/operations/make-cashback-operation", json=request)

    def make_transfer_operation_api(self, request: MakeTransferOperationRequestDict) -> Response:
        """
        Создание операции перевода

        :param request: Словарь с данными счета
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post("/api/v1/operations/make-transfer-operation", json=request)

    def make_purchase_operation_api(self, request: MakePurchaseOperationRequestDict) -> Response:
        """
        Создание операции покупки

        :param request: Словарь с данными счета и категории покупки
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post("/api/v1/operations/make-purchase-operation", json=request)

    def make_bill_payment_operation_api(self, request: MakeBillPaymentOperationRequestDict) -> Response:
        """
        Создание операции оплаты по счету

        :param request: Словарь с данными счета
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post("/api/v1/operations/make-bill-payment-operation", json=request)

    def make_cash_withdrawal_operation_api(self, request: MakeCashWithrawalOperationRequestDict) -> Response:
        """
        Создание операции снятия наличных денег

        :param request: Словарь с данными счета
        :return: Объект httpx.Response с результатом операции.
        """
        return self.post("/api/v1/operations/make-cash-withdrawal-operation", json=request)

    def get_operation(self, operation_id: str) -> GetOperationsResponseDict:
        """
        Получение информации об операции по operation_id

        :param operation_id: Идентификатор операции
        :return: Объект GetOperationsResponseDict с данными об операции.
        """
        response = self.get_operation_api(operation_id)
        return response.json()

    def get_operation_receipt(self, operation_id: str) -> OperationReceiptDict:
        """
       Получение чека по операции по operation_id

       :param operation_id: Идентификатор операции
       :return: Объект OperationReceiptDict с чеком об операции.
       """
        response = self.get_operation_receipt_api(operation_id)
        return response.json()

    def get_operations(self, account_id: str) -> GetOperationsResponseDict:
        """
        Получение списка операций для определенного счета

        :param query: Словарь GetOperationsQueryDict с параметрами запроса
        :return: Объект GetOperationsResponseDict со списком операций.
        """
        query = GetOperationsQueryDict(accountId=account_id)
        response = self.get_operations_api(query)
        return response.json()

    def get_operations_summary(self, account_id: str) -> GetOperationsSummaryResponseDict:
        """
        Получение статистики по операциям для определенного счета

        :param query: Словарь GetOperationsSummaryQueryDict с параметрами запроса
        :return: Объект GetOperationsSummaryResponseDict со статистикой по операциям.
        """
        query = GetOperationsSummaryQueryDict(accountId=account_id)
        response = self.get_operations_summary_api(query)
        return response.json()

    def make_fee_operation(self, card_id: str, account_id: str) -> GetOperationsResponseDict:
        """
        Создание операции комиссии

        :param request: Словарь MakeFeeOperationRequestDict с данными счета
        :return: Объект GetOperationsResponseDict с результатом операции.
        """
        request = MakeFeeOperationRequestDict(
            status="COMPLETED",
            amount=55.77,
            cardId=card_id,
            accountId=account_id
        )
        response = self.make_fee_operation_api(request)
        return response.json()

    def make_top_up_operation(self, card_id: str, account_id: str) -> GetOperationsResponseDict:
        """
        Создание операции пополнения

        :param request: Словарь MakeTopUpOperationRequestDict с данными счета
        :return: Объект GetOperationsResponseDict с результатом операции.
        """
        request = MakeTopUpOperationRequestDict(
            status="COMPLETED",
            amount=1500.11,
            cardId=card_id,
            accountId=account_id
        )
        response = self.make_top_up_operation_api(request)
        return response.json()

    def make_cashback_operation(self, card_id: str, account_id: str) -> GetOperationsResponseDict:
        """
        Создание операции кэшбека

        :param request: Словарь MakeCashbackOperationRequestDict с данными счета
        :return: Объект GetOperationsResponseDict с результатом операции.
        """
        request = MakeCashbackOperationRequestDict(
            status="COMPLETED",
            amount=55.77,
            cardId=card_id,
            accountId=account_id
        )
        response = self.make_cashback_operation_api(request)
        return response.json()

    def make_transfer_operation(self, card_id: str, account_id: str) -> GetOperationsResponseDict:
        """
        Создание операции перевода

        :param request: Словарь MakeTransferOperationRequestDict с данными счета
        :return: Объект GetOperationsResponseDict с результатом операции.
        """
        request = MakeTransferOperationRequestDict(
            status="COMPLETED",
            amount=55.77,
            cardId=card_id,
            accountId=account_id
        )
        response = self.make_transfer_operation_api(request)
        return response.json()

    def make_purchase_operation(self, card_id: str, account_id: str) -> GetOperationsResponseDict:
        """
        Создание операции покупки

        :param request: Словарь MakePurchaseOperationRequestDict с данными счета и категории покупки
        :return: Объект GetOperationsResponseDict с результатом операции.
        """
        request = MakePurchaseOperationRequestDict(
            status="COMPLETED",
            amount=55.77,
            cardId=card_id,
            accountId=account_id
        )
        response = self.make_purchase_operation_api(request)
        return response.json()

    def make_bill_payment_operation(self, card_id: str, account_id: str) -> GetOperationsResponseDict:
        """
        Создание операции оплаты по счету

        :param request: Словарь MakeBillPaymentOperationRequestDict с данными счета
        :return: Объект GetOperationsResponseDict с результатом операции.
        """
        request = MakeBillPaymentOperationRequestDict(
            status="COMPLETED",
            amount=55.77,
            cardId=card_id,
            accountId=account_id
        )
        response = self.make_bill_payment_operation_api(request)
        return response.json()

    def make_cash_withdrawal_operation(self, card_id: str, account_id: str) -> GetOperationsResponseDict:
        """
        Создание операции снятия наличных денег

        :param request: Словарь MakeCashWithrawalOperationRequestDict с данными счета
        :return: Объект GetOperationsResponseDict с результатом операции.
        """
        request = MakeCashWithrawalOperationRequestDict(
            status="COMPLETED",
            amount=55.77,
            cardId=card_id,
            accountId=account_id
        )
        response = self.make_cash_withdrawal_operation_api(request)
        return response.json()

def build_operations_gateway_http_client() -> OperationsGatewayHTTPClient:
    """
    Функция создаёт экземпляр OperationsGatewayHTTPClient с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию OperationsGatewayHTTPClient.
    """
    return OperationsGatewayHTTPClient(client=build_gateway_http_client())