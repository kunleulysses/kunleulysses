from __future__ import annotations

from enum import StrEnum
from typing import Protocol
from uuid import UUID


class ProcessState(StrEnum):
    INTAKE_PENDING = "intake_pending"
    INTAKE_RECEIVED = "intake_received"
    CONTENT_REVIEW = "content_review"
    ART_DIRECTION = "art_direction"
    ART_GENERATION = "art_generation"
    RENDERING = "rendering"
    AUTOMATED_QA = "automated_qa"
    HUMAN_QA = "human_qa"
    PROOF_READY = "proof_ready"
    PROOF_SENT = "proof_sent"
    REVISION_REQUESTED = "revision_requested"
    APPROVED = "approved"
    PRODUCTION_QUEUED = "production_queued"
    PRODUCTION_SUBMITTED = "production_submitted"
    IN_PRODUCTION = "in_production"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    RETENTION_PENDING = "retention_pending"
    CONTENT_DELETED = "content_deleted"
    CANCELED = "canceled"
    EXCEPTION = "exception"


TERMINAL_STATES = frozenset({ProcessState.CONTENT_DELETED, ProcessState.CANCELED})
PRE_RELEASE_CANCELABLE_STATES = frozenset(
    {
        ProcessState.INTAKE_PENDING,
        ProcessState.INTAKE_RECEIVED,
        ProcessState.CONTENT_REVIEW,
        ProcessState.ART_DIRECTION,
        ProcessState.ART_GENERATION,
        ProcessState.RENDERING,
        ProcessState.AUTOMATED_QA,
        ProcessState.HUMAN_QA,
        ProcessState.PROOF_READY,
        ProcessState.PROOF_SENT,
        ProcessState.REVISION_REQUESTED,
        ProcessState.APPROVED,
        ProcessState.PRODUCTION_QUEUED,
        ProcessState.EXCEPTION,
    }
)

ALLOWED_TRANSITIONS: dict[ProcessState, frozenset[ProcessState]] = {
    ProcessState.INTAKE_PENDING: frozenset(
        {ProcessState.INTAKE_RECEIVED, ProcessState.CANCELED, ProcessState.EXCEPTION}
    ),
    ProcessState.INTAKE_RECEIVED: frozenset(
        {ProcessState.CONTENT_REVIEW, ProcessState.CANCELED, ProcessState.EXCEPTION}
    ),
    ProcessState.CONTENT_REVIEW: frozenset(
        {ProcessState.ART_DIRECTION, ProcessState.CANCELED, ProcessState.EXCEPTION}
    ),
    ProcessState.ART_DIRECTION: frozenset(
        {ProcessState.ART_GENERATION, ProcessState.CANCELED, ProcessState.EXCEPTION}
    ),
    ProcessState.ART_GENERATION: frozenset(
        {ProcessState.RENDERING, ProcessState.CANCELED, ProcessState.EXCEPTION}
    ),
    ProcessState.RENDERING: frozenset(
        {ProcessState.AUTOMATED_QA, ProcessState.CANCELED, ProcessState.EXCEPTION}
    ),
    ProcessState.AUTOMATED_QA: frozenset(
        {ProcessState.HUMAN_QA, ProcessState.RENDERING, ProcessState.EXCEPTION}
    ),
    ProcessState.HUMAN_QA: frozenset(
        {ProcessState.PROOF_READY, ProcessState.RENDERING, ProcessState.EXCEPTION}
    ),
    ProcessState.PROOF_READY: frozenset(
        {ProcessState.PROOF_SENT, ProcessState.RENDERING, ProcessState.EXCEPTION}
    ),
    ProcessState.PROOF_SENT: frozenset(
        {ProcessState.REVISION_REQUESTED, ProcessState.APPROVED, ProcessState.EXCEPTION}
    ),
    ProcessState.REVISION_REQUESTED: frozenset(
        {
            ProcessState.INTAKE_RECEIVED,
            ProcessState.CONTENT_REVIEW,
            ProcessState.ART_DIRECTION,
            ProcessState.RENDERING,
            ProcessState.EXCEPTION,
        }
    ),
    ProcessState.APPROVED: frozenset({ProcessState.PRODUCTION_QUEUED, ProcessState.EXCEPTION}),
    ProcessState.PRODUCTION_QUEUED: frozenset(
        {ProcessState.PRODUCTION_SUBMITTED, ProcessState.EXCEPTION}
    ),
    ProcessState.PRODUCTION_SUBMITTED: frozenset(
        {ProcessState.IN_PRODUCTION, ProcessState.CANCELED, ProcessState.EXCEPTION}
    ),
    ProcessState.IN_PRODUCTION: frozenset({ProcessState.SHIPPED, ProcessState.EXCEPTION}),
    ProcessState.SHIPPED: frozenset({ProcessState.DELIVERED, ProcessState.EXCEPTION}),
    ProcessState.DELIVERED: frozenset({ProcessState.RETENTION_PENDING, ProcessState.EXCEPTION}),
    ProcessState.RETENTION_PENDING: frozenset(
        {ProcessState.CONTENT_DELETED, ProcessState.EXCEPTION}
    ),
    ProcessState.EXCEPTION: frozenset(set(ProcessState) - TERMINAL_STATES),
    ProcessState.CONTENT_DELETED: frozenset(),
    ProcessState.CANCELED: frozenset({ProcessState.CONTENT_DELETED}),
}


class InvalidTransition(ValueError):
    pass


def assert_transition(current: ProcessState, target: ProcessState) -> None:
    if target is ProcessState.CANCELED and current in PRE_RELEASE_CANCELABLE_STATES:
        return
    if target not in ALLOWED_TRANSITIONS[current]:
        raise InvalidTransition(f"invalid workflow transition: {current.value} -> {target.value}")


class WorkflowHooks(Protocol):
    """Boundary implemented by AI/rendering/fulfillment workers, never by request routes."""

    async def on_event(self, event_type: str, process_id: UUID) -> None: ...
