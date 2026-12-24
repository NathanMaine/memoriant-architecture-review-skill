# Audit and remediation plan

## 1. Platform intent and definition of good completion

A Markdown-only plugin: one skill and one agent that turn an architecture brief into a structured review and append an evidence record.

| Dimension | Good completion means |
|---|---|
| Outcome | The plugin installs with the documented commands; a valid brief yields summary, risks, tradeoffs, questions, checklist and one JSONL record. |
| Reliability | An incomplete or malformed brief is reported, not guessed; the log is only appended to. |
| Security and boundaries | The documentation states truthfully where brief content goes; no source or infrastructure files are modified. |
| Verification | `claude plugin validate` and `python3 -m unittest discover -s tests` pass. |

## 2. Baseline health

| Check | Baseline |
|---|---|
| Tests | none existed (0 passed, 0 failed) |
| `claude plugin validate .` | failed, 1 error (`agents`) |
| Marketplace add | impossible, no `marketplace.json` |
| Linter / typechecker | none configured |

## 3. Findings

| ID | Sev | Status | Category | Location | Failure mode | Fix | Verification |
|---|---|---|---|---|---|---|---|
| F1 | P0 | COMPLETED | Install | `.claude-plugin/plugin.json:22`, missing `marketplace.json` | Manifest failed validation and there was no marketplace entry, so the plugin could not be installed | Use default agent discovery; add `marketplace.json` | `tests/test_plugin.py::Install` |
| F2 | P1 | COMPLETED | Install docs | `README.md:33-41`, `gemini-extension.json:35` | `claude mcp add <name>` errors out; cloning into `~/.claude/plugins` does not load a plugin | Document `/plugin` commands and `--plugin-dir` | `tests/test_plugin.py::Install::test_documented_claude_commands` |
| F3 | P1 | COMPLETED | Data boundary | `README.md:130-132`, `AGENTS.md:82`, `SECURITY.md:17-30` | `LLM_API_KEY`, `LLM_BASE_URL`, `LLM_MODEL` and a "stub mode" were documented but nothing uses them. A user pointing them at a private endpoint would wrongly believe briefs went only there | Remove the settings; state that the host assistant's model processes briefs | `tests/test_plugin.py::DocumentedConfiguration` |
| F4 | P2 | DEFERRED | Half-wired | `agents/architecture-review-agent.md` Workflow | The agent does not refer to the skill and gives no default log path or record format, so agent and skill runs may log differently | Point the agent at the skill's Steps 2 to 5 | Compare a run of each |
| F5 | P3 | DEFERRED | Contradiction | `skills/architecture-review/SKILL.md` Step 3 | The Markdown checklist drops the `missing/present/unknown` status the JSON carries | Show the status | Manual |
| F6 | P3 | DEFERRED | Contradiction | `README.md` Sample Output | Sample omits the Tradeoffs section the agent says is never omitted | Add it | Manual |
| F7 | P3 | DEFERRED | Maintenance | `agents/architecture-review-agent.md:4` | Agent pins an older model ID | Use an alias or inherit | Manual |

## 4. Remediation batch and backlog

Executed: F1 to F3. Deferred: F4 to F7.

**Open product decisions**
- If a separate, user-chosen LLM endpoint was intended (as in the referenced CLI prototype), it needs code this plugin does not have.

**Open questions (not verifiable here)**
- `codex install`, `codex run` and `gemini extension install` may not be real commands; neither CLI was exercised, so they are unchanged.
- The skill was not run end to end by a model against a sample brief.

## 5. Post-remediation health

| Check | Baseline | Final |
|---|---|---|
| Tests | 0 | 4 passed, 0 failed |
| Plugin validation errors | 1 | 0 |
| `ruff check --isolated tests` | n/a | clean |

The install test is skipped where the `claude` CLI is not installed.
