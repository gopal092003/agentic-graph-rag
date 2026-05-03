# packages/graph/tenant.py

from typing import Dict


class TenantContext:
    """
    Handles multi-tenant graph isolation.
    """

    def __init__(self, tenant_id: str) -> None:
        if not tenant_id:
            raise ValueError("tenant_id is required")

        self.tenant_id = tenant_id

    def apply_to_labels(self, label: str) -> str:
        """
        Prefix label with tenant identifier.
        """
        return f"{self.tenant_id}_{label}"

    def inject_filter(self) -> Dict[str, str]:
        """
        Inject tenant filter into query parameters.
        """
        return {"tenant_id": self.tenant_id}