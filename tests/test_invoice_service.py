from __future__ import annotations

import json
from datetime import date
from typing import List

import httpx
import pytest

from cheqi import CheqiApiError, CheqiSDK
from cheqi.config import Environment
from cheqi.models import IdentificationDetails

GRANT_ID = "5c5f6883-e36b-41ef-b9ed-c43454ac546c"


def test_invoices_use_the_buyers_grant_and_payment_routes() -> None:
    requests: List[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        if len(requests) == 1:
            return httpx.Response(200, json={"routeFound": True})
        return httpx.Response(204)

    with httpx.Client(transport=httpx.MockTransport(handler)) as http_client:
        sdk = CheqiSDK(environment=Environment.SANDBOX, api_key="example_api_key", http_client=http_client)
        sdk.matching_service.match_customer(IdentificationDetails(invoice_grant_id=GRANT_ID))
        sdk.invoice_service.confirm_payment("CHQ/1", date(2027, 1, 28))
        sdk.invoice_service.withdraw_payment("CHQ/1")
        with pytest.raises(CheqiApiError):
            sdk.invoice_service.confirm_payment(" ", date(2027, 1, 28))

    assert [(r.method, r.url.raw_path.decode()) for r in requests] == [
        ("POST", "/recipient/resolve"),
        ("PUT", "/invoices/CHQ%2F1/payment"),
        ("DELETE", "/invoices/CHQ%2F1/payment"),
    ]
    assert json.loads(requests[0].content) == {"invoiceGrantId": GRANT_ID}
    assert json.loads(requests[1].content) == {"paidAt": "2027-01-28"}
