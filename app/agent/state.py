from typing import TypedDict, Literal
from uuid import UUID

Intent = Literal["none", "accept", "reject"]

class LeadDraft(TypedDict):
    draft_id: UUID
    collected_qual_fields: dict[str, str]
    contact_token: str | None
    intent: Intent
