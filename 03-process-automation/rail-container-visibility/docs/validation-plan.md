# Validation and Roadmap

| Milestone | Evidence required | Status |
|---|---|---|
| Map existing workflow and inputs | Internal field inventory, source permissions, user requirements | Existing prototype; documentation incomplete |
| Public demo | Synthetic inputs, reproducible outputs, unit tests | Implemented in this portfolio edition |
| Reliable collection | Authorized access, failure logging, retry, session handling, freshness checks | Planned / not demonstrated publicly |
| Rule validation | Dispatcher-reviewed test set, exception coverage, false negatives and false positives | Planned |
| Operational pilot | User feedback, daily run success, unresolved errors | Not verified |
| Business impact | Comparable manual and automated processing-time samples | Not measured |
| AI extension | Validated data, appropriate use case, human review | Future exploration |

## Measurement plan

Record comparable manual and automated runs on similar workloads. Include failed records and human review time.

- Coverage = containers successfully matched / containers expected.
- Collection success rate = successful authorized lookups / attempted authorized lookups.
- Manual time saved = baseline labor-minutes minus automated workflow labor-minutes, including review and error recovery.
- Exception recall = correctly flagged true exceptions / all dispatcher-confirmed exceptions.
- Exception precision = correctly flagged true exceptions / all flagged exceptions.
- Track time-sensitive misses separately; do not treat demo results as operational savings.

No production KPI values are asserted.
