"""Embed the resolved seller in the digital copy only."""

import json
from typing import Optional

from cheqi.exceptions import CheqiSDKError, ErrorCodes
from cheqi.models.generated.receipt_supplier_party import ReceiptSupplierParty


def with_supplier_party(payload_json: str, supplier: Optional[ReceiptSupplierParty]) -> str:
    if supplier is None:
        return payload_json
    document = json.loads(payload_json)
    if not isinstance(document, dict):
        raise CheqiSDKError("Expected a JSON document object", ErrorCodes.VALIDATION_ERROR)
    document["supplierParty"] = supplier.model_dump(mode="json", by_alias=True, exclude_none=True)
    return json.dumps(document, separators=(",", ":"), ensure_ascii=False)
