from dataclasses import dataclass, field

from app.schemas.agent_schema import DialogState


@dataclass(frozen=True, slots=True)
class DialogueContext:
    state: DialogState = DialogState.GREETING
    qualification: dict[str, str] = field(default_factory=dict)
    contact: dict[str, str] | None = None
    lead_intent_confirmed: bool = False
    contact_refusals: int = 0
    contact_opt_out: bool = False
    lead_intent_confirmation_pending: bool = False
    expected_qualification_field: str | None = None
