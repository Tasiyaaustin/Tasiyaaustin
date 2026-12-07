# Decision Rules (Demo)

- Join on normalized container identifier and railroad. Sample identifiers are intentionally fictional; no ISO 6346 check is implemented.
- Duplicate internal keys stop processing for reconciliation; duplicate source keys are flagged rather than selecting an arbitrary row.
- An absent source record, unsupported status, malformed date or source older than one calendar day is flagged for review. Timestamp freshness uses calendar dates for this fixed demo; production needs timezone-aware timestamps and service-level thresholds.
- Internal LFD, BNSF-style storage LFD and UP-style first chargeable day remain separate. Conflicts require review. A date approaching or passing is a prompt to verify the applicable deadline, not a calculation of storage charges.
- Pickup is marked DONE only when an internal pickup date and matching source pickup status exist without other flags. Conflicts require confirmation.
- HIGH overrides MEDIUM and REVIEW; flags and actions remain visible. Unmatched source records are separately marked REVIEW because ownership is unconfirmed.
- Update_Need contains records requiring verification or internal record review; it does not authorize automatic updates.

All rules are illustrative and require operational validation before use. No official railroad policy or API schema is implied.
