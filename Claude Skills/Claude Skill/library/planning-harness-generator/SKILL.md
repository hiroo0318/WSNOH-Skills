---
name: planning-harness-generator
description: "Set up or repair a lightweight personal-project planning harness in a local project folder, shared by Claude Code and Codex. Use when the user asks to create or improve the project harness, such as '기획 하네스 만들어줘', '기본 하네스 보완해줘', '하네스 세팅해줘'. Standalone requests for a project instruction file, a note, or a decision entry do not trigger harness setup. Not for company work that uses Living Plan."
---

# Planning Harness Generator

Create a small, reusable baseline so Claude Code and Codex can take turns on a personal project and retain its goal, requirements, decisions, and handoffs. The current tool owns planning, execution, tool selection, and verification. Use available skills for specialized work. Keep one tool responsible for the current task.

## Claude environment

- This skill writes files into a local project folder. Work directly when this session can reach the folder: in Claude Code, or in a desktop-linked session where the folder is connected (use the device shell and file tools there).
- If the target folder is not reachable, ask the user to open it in Claude Code or connect it, and do not write the files anywhere else. If the user only wants the contents, output each file as text for manual placement and say so.
- In a claude.ai Project chat with no project folder, the Project's instructions and memory already keep the context. This harness is for project folders that Codex and Claude Code share.
- Claude's own memory and conversation history are not the handoff record. Record handoffs in `WORKLOG.md` so Codex can read them too.

## Target and path

- Use the project folder the user names, or the current folder when it clearly identifies the target project. Resolve ambiguity before writing.
- Read the applicable `AGENTS.md`, the project's `CLAUDE.md` and existing harness files, and project sources needed to fill a real gap. Prefer current user instructions and confirmed project material. Surface conflicts with recorded decisions.
- Use the existing harness location when repairing a project, including legacy `.codex/` layouts. If there is no harness yet, use `.harness/`. Do not use `.claude/` as the harness location; Claude Code keeps its own settings there. If there are competing copies and the authoritative one is unclear, resolve that before writing.
- Record the actual project-relative harness path once in `AGENTS.md`, for example `하네스 파일 위치: .harness/`. Use it for all harness files and instructions. Migrate only at the user's request, updating relevant references together so both tools read the same files.

## Create or repair

| Path | Contents |
|---|---|
| `AGENTS.md` | Shared project rules, actual harness path, and the working rules below |
| `CLAUDE.md` | Import `AGENTS.md` once. A new file at the project root contains just `@AGENTS.md`. If the project already uses `CLAUDE.md` or `.claude/CLAUDE.md`, edit that file, add the import only if absent, and keep the existing Claude-specific instructions. The import path is relative to the file that contains it (`@../AGENTS.md` from `.claude/CLAUDE.md`) |
| `<harness>/PROJECT_CONTEXT.md` | Current project snapshot and requirements |
| `<harness>/DECISIONS.md` | History of material decisions |
| `<harness>/WORKLOG.md` | Handoff history. Create it even if there are no handoffs yet |

Add missing files and make targeted edits to existing ones. Preserve user text, existing rules, and managed blocks or markers. For existing documents, reuse equivalent headings and identifiers. A second run should produce no duplicate rules, imports, sections, requirements, decisions, or handoff entries. Report conflicts that cannot be reconciled safely.

### Working rules to record in AGENTS.md

- At the start of project work, read `PROJECT_CONTEXT.md` from the recorded path. When continuing prior work, also read up to the latest three active `WORKLOG.md` entries.
- Read `DECISIONS.md` when the task depends on or may change a prior decision.
- In the same task, update `PROJECT_CONTEXT.md` when a requirement, scope, constraint, status, or deliverable is confirmed or changes. Keep assumptions and open items separate from confirmed facts.
- Add a new `DECISIONS.md` entry for a material decision. Preserve previous entries and link a superseding entry to its predecessor.
- Record a short entry in `WORKLOG.md` when handing off work or pausing it before completion. Apply the handoff rules below, including how to carry forward and close open items, and when to archive. Record these rules in `AGENTS.md` so either tool can follow them after setup without loading this skill.

### PROJECT_CONTEXT.md

For a new file, use these headings in order. Mark missing facts `확인 필요`. Ask only when an unresolved choice materially changes the setup.

```
## 목적
## 산출물 · 완료 기준
## 현재 단계
## 요건
## 범위 · 제외
## 제약
## 확정 사항
## 미확정 · 확인 필요
```

Use observable completion criteria. Record one requirement per line with a stable ID such as `R-01` and status `확정`, `검토중`, or `보류`. Update the status in place.

### DECISIONS.md

```
### D-001 (YYYY-MM-DD) 결정 제목
- 결정:
- 근거:
- 영향:
- 대체: D-00x
```

Include `대체` only when superseding a recorded decision. Include alternatives only if they were considered.

### WORKLOG.md

- Add each handoff at the top. Record the date, tool, work completed or changed, verification results (including checks not run), unresolved items, and the next step. Keep confirmed requirements and current facts in `PROJECT_CONTEXT.md` and material decisions in `DECISIONS.md`.
- If an unresolved item from an earlier handoff is still open at the next handoff, check `미확정 · 확인 필요` in `PROJECT_CONTEXT.md`. Add it only if an equivalent item is absent and mark the current WORKLOG item `→ CONTEXT 반영` once the context contains it. Refer to the existing context item on later handoffs.
- When an item is resolved, remove it from the open list. Put confirmed requirements in `요건`, other confirmed facts in `확정 사항` as applicable, and material decisions in `DECISIONS.md`. Preserve past handoff entries.
- When the active log exceeds 30 entries, move the oldest excess entries to the top of `WORKLOG-archive.md` in the same folder, keeping both files newest first. Create the archive only when needed. Preserve every moved entry and verify that it is recorded in the archive before removing it from the active log.

## Finish

Verify the root instruction files point to the intended shared rules and actual harness path, and that the `CLAUDE.md` import resolves to the existing `AGENTS.md`. Verify the three harness documents exist there and that existing rules, decisions, and handoff history were preserved. Report created or updated files and remaining `확인 필요` items.
