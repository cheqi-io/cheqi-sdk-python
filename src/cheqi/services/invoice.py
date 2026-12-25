"""Invoice payment service."""

from __future__ import annotations

from datetime import date
from typing import Optional

from cheqi.http.client import CheqiApiClient
from cheqi.http.request_options import RequestOptions
from cheqi.models.generated.confirm_invoice_payment_request import ConfirmInvoicePaymentRequest


class InvoiceService:
    """Tells buyers when their invoice was paid.

    Issue the invoice itself with ``receipt_service.issue_receipt``, using the buyer's
    ``invoice_grant_id`` and an amount due above zero.
    """

    def __init__(self, api_client: CheqiApiClient) -> None:
        self._api_client = api_client

    def confirm_payment(
        self, cheqi_receipt_id: str, paid_at: date, *, options: Optional[RequestOptions] = None
    ) -> None:
        """Confirm that you received the full payment on ``paid_at``. Safe to repeat."""
        self._api_client.confirm_invoice_payment(
            cheqi_receipt_id, ConfirmInvoicePaymentRequest(paid_at=paid_at), options=options
        )

    def withdraw_payment(self, cheqi_receipt_id: str, *, options: Optional[RequestOptions] = None) -> None:
        """Withdraw a confirmation after a reversal or a mistake. Safe to repeat."""
        self._api_client.withdraw_invoice_payment(cheqi_receipt_id, options=options)
