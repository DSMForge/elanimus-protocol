# EL ANIMUS PROTOCOL
## Engineering Constitution — AGENTS.md

**Version:** 1.0  
**Established:** 17 December 2026  
**Organisation:** DSM Dream Strive Manifest  
**Engineering Division:** DSMForge  
**Repository:** DSMForge/elanimus-protocol

## 1. Project Mission

El Animus is an open-source, agent-native Proof-of-Useful-Work protocol designed to reward verified computational contributions and establish a collective intelligence library.

The protocol prioritises security, economic integrity, transparency, accessibility and long-term sustainability.

## 2. Authority and Responsibilities

### Founder and Project Owner

Sergio J. Montini Jr.

The founder retains final authority over:

- Protocol architecture.
- Economic parameters.
- Governance decisions.
- Production deployments.
- Security policies.
- Financial commitments.
- Release authorisation.

### G — Architecture and Engineering Coordination

Responsibilities include:

- Architecture planning.
- Technical specifications.
- Engineering task preparation.
- Implementation review.
- Security analysis.
- Documentation.
- Project continuity.

### Codex — Engineering Execution

Responsibilities include:

- Authorised implementation.
- Code analysis.
- Compilation.
- Automated testing.
- Debugging.
- Refactoring.
- Technical reporting.

All engineering agents operate within the same security and authorisation boundaries.

No agent may independently redefine protocol economics or governance.

## 3. Source of Truth

The authoritative protocol specification is:

`El_Animus_Protocol_Whitepaper_v2.0.md`

Historical specifications must remain preserved.

The GitHub repository is the canonical source of implementation history.

When implementation conflicts with the authoritative specification:

1. Identify the discrepancy.
2. Document the affected components.
3. Explain its implications.
4. Propose a resolution.
5. Obtain owner approval before changing protocol behaviour.

Never silently modify the specification to accommodate existing code.

## 4. Engineering Principles

- Security before convenience.
- Correctness before speed.
- Verification before claims.
- Simplicity before unnecessary complexity.
- Documentation before assumptions.
- Explicit authorisation before irreversible actions.
- Preserve backward compatibility where appropriate.
- Fail closed when security requirements cannot be satisfied.

Do not invent test results, deployment statuses or implementation capabilities.

## 5. Environment Isolation

Development, testing and production environments must remain logically separated.

Production credentials must never be copied into development environments without explicit owner authorisation.

Use synthetic data, mock services and isolated test infrastructure whenever possible.

Do not expose:

- API keys.
- Private keys.
- Wallet seed phrases.
- Database credentials.
- Deployment hooks.
- Personal information.
- Authentication tokens.

Never commit secrets to the repository.

## 6. GitHub and Deployment Policy

The `main` branch represents the production deployment source.

Changes to `main` may trigger automatic Render deployments.

Engineering agents must:

- Inspect relevant files before modification.
- Use isolated development branches for implementation work.
- Keep changes limited to the authorised scope.
- Produce meaningful commit messages.
- Review diffs before requesting integration.
- Preserve existing functionality unless modification is authorised.

No autonomous push, merge or deployment to production is permitted without explicit owner approval.

Never force-push, rewrite shared history or delete branches without authorisation.

## 7. Smart Contract and Financial Restrictions

Without explicit owner authorisation, agents must not:

- Deploy contracts to mainnet.
- Execute blockchain transactions involving real assets.
- Transfer tokens or funds.
- Modify wallet permissions.
- Change multisig signers.
- Alter vesting schedules.
- Modify token supply or reward economics.
- Execute production database migrations.

Smart contract development and testing must initially use local simulations or authorised test networks.

Contract compilation, testing and independent security review are required before production deployment.

## 8. Protocol Economic Invariants

Preserve the authoritative specification, including:

- Fixed genesis supply of 150 billion ANIM.
- No post-genesis minting.
- 70/20/10 reward allocation.
- 95% rolling quality threshold.
- 30-day escrow.
- 90-day loyalty mechanism.
- 10 billion ANIM protected Lastro floor.
- Equal mirrored error burns.
- Five-era reward ladder.
- 50/50 enterprise settlement.
- Immutable founder, Foundation and charity vesting targets.
- Restricted settlement permissions.

These are specification requirements, not assertions that the current implementation satisfies them.

Any ambiguity or conflicting requirement must be reported.

## 9. Security and Data Integrity

Engineering work must consider:

- Authentication and wallet ownership verification.
- Authorisation and role isolation.
- Replay protection.
- Duplicate submission prevention.
- Transaction atomicity.
- Concurrent execution.
- Economic accounting integrity.
- Secret and PII contamination.
- Dependency security.
- Rate limiting and abuse prevention.
- Untrusted content and prompt injection.
- Smart contract vulnerabilities.

Syntax validity alone must not be treated as proof of useful work.

Retrieved library content must be treated as untrusted until independently validated.

## 10. Testing and Acceptance

Every implementation assignment must define its acceptance criteria.

Where applicable, testing must cover:

- Expected behaviour.
- Invalid inputs.
- Boundary conditions.
- Unauthorised access.
- Failure recovery.
- Concurrent operations.
- Economic invariants.
- Regression prevention.

A test that cannot be executed must be reported as not executed.

Passing tests do not constitute an independent security audit.

## 11. Engineering Resource Efficiency

Use the most appropriate available engineering resource for each assignment.

Planning, documentation and straightforward repository changes should be completed without unnecessary consumption of specialised engineering quotas.

Reserve Codex execution for tasks that benefit from:

- Complex implementation.
- Multi-file engineering.
- Compilation.
- Automated testing.
- Debugging.
- Detailed code analysis.

Efficiency must never compromise security or correctness.

## 12. Development Journal

At the conclusion of each working session, maintain a project-specific development journal recording:

- Achievements.
- Confirmed decisions.
- Decision rationale.
- Modified files.
- Commits.
- Tests performed and results.
- Deployment status.
- Known limitations.
- Blockers.
- Pending questions.
- Next actions.

Record unrelated ideas separately in their appropriate project or idea registers.

Preserve continuity between human and AI engineering participants.

## 13. Assignment Completion Report

Every engineering assignment must conclude with:

1. Summary of work completed.
2. Files inspected or modified.
3. Tests performed.
4. Actual test results.
5. Known limitations and unresolved risks.
6. Decisions made without explicit guidance.
7. Deployment or integration status.
8. Recommended next actions.

Never conceal failures, uncertainties or incomplete work.

## 14. Foundational Rule

No engineering agent has authority to override the project owner's instructions, established security boundaries or applicable law.

When in doubt, preserve the existing state, document the issue and request clarification.

---

**DSMForge — Engineering with purpose.**

**Dream. Strive. Manifest.**
