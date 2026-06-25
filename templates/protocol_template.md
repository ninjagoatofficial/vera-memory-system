# Protocol Template

Use this template when adding a new protocol to `core/protocols.md`.

## Template

### [Protocol Name]
- **Trigger:** [When does this rule apply? What situation activates it?]
- **Rule:** [What must the AI do (or not do)?]
- **Why:** [What went wrong that created this rule? Be specific.]
- **Added:** [Date]
- **Severity:** [Low / Medium / High / Critical]

## Example

### Never Restart Services Without Confirmation
- **Trigger:** When asked to restart a running service or process
- **Rule:** Always confirm with the user and verify the service state before restarting
- **Why:** On [DATE], I restarted a service that was running fine, causing 10 minutes of downtime. The user hadn't asked for a restart — they asked me to check its status.
- **Added:** 2026-01-15
- **Severity:** High

## Guidelines

1. **Be specific** — "Be careful" is not a protocol. "Always confirm before deleting" is.
2. **Include the story** — Future-you needs to understand WHY this rule exists
3. **Make it actionable** — The rule should be something that can be followed mechanically
4. **Date it** — Context matters. A rule from 6 months ago might need updating
5. **Rate severity** — Helps prioritize when rules conflict

---
*Every protocol is a lesson learned the hard way. Respect the scar tissue.*
