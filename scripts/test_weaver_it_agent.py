"""Checks on the Weaver IT agent definitions in `.claude/agents/` (decision 0020).

The owner's rule is that Weaver IT's rules and instructions are its package
folder, `skills/engineering/weaver-it`. The two agent files are host adapters:
they start the agent and point it at that folder. These tests keep them that
way:

  * each adapter finds the checkout, points at the rulebook and copies none
    of its text;
  * what the host grants each agent is what the adapters say it grants
    (neither can start or message other agents, only the lead can invoke a host
    skill, the reviewer has no file-editing tools, neither gets a connector or a tool
    nobody reviewed, and no adapter widens its own permissions);
  * nothing else is committed under `.claude/`, so no session is switched to
    an agent and no skill is loaded for every session of this repository.

They check files and configuration. They do not show that a model follows the
rulebook; that is evaluation (foundation/EVALUATION.md).
"""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
AGENTS_DIR = REPO / ".claude" / "agents"
RULEBOOK = REPO / "skills" / "engineering" / "weaver-it"
RULEBOOK_ENTRY = "skills/engineering/weaver-it/SKILL.md"

LEAD = "weaver-it"
REVIEWER = "weaver-it-reviewer"
EXPECTED = (LEAD, REVIEWER)
FIND_CHECKOUT = "git rev-parse --show-toplevel"

# Frontmatter fields Claude Code documents for a subagent file
# (code.claude.com/docs/en/sub-agents, read 2026-11-27). Claude Code ignores a
# field it does not recognize without reporting it, so a misspelled field would
# silently do nothing; the test rejects anything not on this list.
DOCUMENTED_FIELDS = {
    "name", "description", "tools", "disallowedTools", "model", "permissionMode", "mcpServers", "hooks",
    "maxTurns", "autoCompactWindow", "skills", "initialPrompt", "memory", "effort", "background",
    "omitClaudeMd", "isolation", "color", "experimental",
}
# Fields that would widen what an agent may do, run code, add connectors or keep
# state between sessions. Adding one is a change of authority, not of wording.
AUTHORITY_FIELDS = {"permissionMode", "hooks", "mcpServers", "memory", "disallowedTools"}
EDIT_TOOLS = {"Edit", "Write", "NotebookEdit"}
# Tools that start, resume or message another agent (code.claude.com/docs/en/tools-reference and
# /sub-agents, read 2026-11-27). Task is the Agent tool's name before Claude Code 2.1.63 and still
# works as an alias in agent definitions. Workflow runs a script that starts many agents.
# SendMessage reaches subagents and the user's other Claude Code sessions.
REACHES_AGENTS = {"Agent", "Task", "Workflow", "SendMessage"}
# The most each agent may be granted, by Claude Code's tool names. A definition may list fewer.
# Adding a name here is a change of authority and needs the same review as the definition.
REVIEWED_TOOLS = {
    REVIEWER: {"Read", "Grep", "Glob", "Bash", "WebSearch", "WebFetch", "TodoWrite"},
    LEAD: {
        "Read", "Grep", "Glob", "Bash", "WebSearch", "WebFetch", "TodoWrite",
        "Edit", "Write", "NotebookEdit", "AskUserQuestion", "TaskCreate", "TaskGet", "TaskUpdate", "TaskList",
        "Skill",  # decision 0025: the lead may use skills installed on the host, under the rulebook
    },
}
MAX_ADAPTER_BYTES = 4096  # the size the package allows one role entry (references/workflow.md)
SHINGLE = 8  # a run of this many words shared with the rulebook counts as copied text

BACKTICKED = re.compile(r"`([^`\n]+)`")


def split(path: Path) -> tuple[dict, str]:
    """Return an agent file's frontmatter and the body after it."""
    text = path.read_text(encoding="utf-8")
    front = validate.parse_frontmatter(text)
    if front is None:
        raise AssertionError(f"{path.name}: no frontmatter; the opening --- must be the first line")
    lines = text.splitlines()
    end = next(i for i, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    return front, "\n".join(lines[end + 1:])


def tool_entries(front: dict) -> list[str]:
    """The `tools` allowlist as written: a YAML list, or a string split on top-level commas."""
    tools = front.get("tools")
    if isinstance(tools, list):
        return [str(t).strip() for t in tools]
    if not isinstance(tools, str):
        return []
    entries, depth, current = [], 0, ""
    for char in tools:
        if char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
        if char == "," and depth == 0:
            entries.append(current.strip())
            current = ""
        else:
            current += char
    entries.append(current.strip())
    return [e for e in entries if e]


def tool_names(front: dict) -> set[str]:
    return {entry.split("(", 1)[0].strip() for entry in tool_entries(front)}


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def shingles(text: str, size: int = SHINGLE) -> set[tuple[str, ...]]:
    tokens = words(text)
    return {tuple(tokens[i:i + size]) for i in range(len(tokens) - size + 1)}


def rulebook_text() -> str:
    """Every instruction file of the package: SKILL.md and its references."""
    files = [RULEBOOK / "SKILL.md", *sorted((RULEBOOK / "references").rglob("*.md"))]
    return "\n".join(path.read_text(encoding="utf-8") for path in files)


def named_paths(body: str) -> set[str]:
    """Repository paths an adapter names in backticks (a slash, no spaces)."""
    return {token.rstrip("/") for token in BACKTICKED.findall(body) if "/" in token and " " not in token}


class AgentFiles(unittest.TestCase):
    def test_exactly_the_two_definitions_are_committed_under_dot_claude(self) -> None:
        # Anything else here changes how every session of this repository starts:
        # settings.json can switch sessions to an agent or add hooks, and a skills/
        # folder loads a skill for every session (the reason decision 0012 gave).
        committed = sorted(
            path.relative_to(REPO).as_posix()
            for path in validate.committable_files(REPO)
            if path.relative_to(REPO).parts[0] == ".claude"
        )
        self.assertEqual(committed, sorted(f".claude/agents/{name}.md" for name in EXPECTED))

    def test_frontmatter_is_documented_fields_only_and_names_match_files(self) -> None:
        for name in EXPECTED:
            with self.subTest(agent=name):
                front, _ = split(AGENTS_DIR / f"{name}.md")
                self.assertEqual(sorted(set(front) - DOCUMENTED_FIELDS), [], "undocumented frontmatter field")
                self.assertEqual(front.get("name"), name)
                self.assertNotIn(":", name)  # reserved for plugin-scoped agent names
                description = front.get("description")
                self.assertIsInstance(description, str)
                self.assertTrue(description.strip())

    def test_each_description_limits_the_agent_to_requests_for_it_by_name(self) -> None:
        # Claude Code chooses an agent from its description. Without this limit ordinary sessions
        # here could be handed to Weaver IT unasked (decision 0020, item 7), and a request for
        # Weaver IT to review something could go to either agent: both descriptions once claimed
        # it (Cursor Bugbot review of PR #64).
        for name in EXPECTED:
            with self.subTest(agent=name):
                front, _ = split(AGENTS_DIR / f"{name}.md")
                description = str(front.get("description"))
                self.assertIn("Use only when the user asks for ", description)
                self.assertTrue(
                    f"{name} by name" in description or f"({name}) by name" in description,
                    "the description does not limit the agent to requests for it by name",
                )
                self.assertNotRegex(description, r"(?i)\buse when\b|proactive")

    def test_no_adapter_changes_its_own_authority(self) -> None:
        for name in EXPECTED:
            with self.subTest(agent=name):
                front, _ = split(AGENTS_DIR / f"{name}.md")
                self.assertEqual(sorted(set(front) & AUTHORITY_FIELDS), [])
                self.assertNotIn("skills", front, "the rulebook is read from its folder, not preloaded from a copy")


class RulesStayInTheFolder(unittest.TestCase):
    def test_the_rulebook_is_where_the_adapters_say(self) -> None:
        entry = REPO / RULEBOOK_ENTRY
        self.assertTrue(entry.is_file(), entry)
        front = validate.parse_frontmatter(entry.read_text(encoding="utf-8"))
        self.assertEqual(front.get("name"), "weaver-it")

    def test_every_adapter_points_at_the_rulebook_and_every_path_it_names_exists(self) -> None:
        for name in EXPECTED:
            with self.subTest(agent=name):
                _, body = split(AGENTS_DIR / f"{name}.md")
                paths = named_paths(body)
                self.assertIn(RULEBOOK_ENTRY, paths)
                for rel in sorted(paths):
                    self.assertTrue((REPO / rel).exists(), f"{name}.md names `{rel}`, which is not in the repository")

    def test_every_adapter_says_where_the_lesson_records_are(self) -> None:
        # The rulebook tells the agent to recall and record lessons (decision 0022) but, being
        # portable, does not say where an organisation keeps them. On this host that is a fact
        # for the adapter, like the path of the auditor skill. It names the records and their
        # template, not another skill: loading one would exceed the package's context budget.
        for name in EXPECTED:
            with self.subTest(agent=name):
                _, body = split(AGENTS_DIR / f"{name}.md")
                paths = named_paths(body)
                self.assertIn("knowledge", paths)  # named_paths drops the trailing slash
                self.assertIn("knowledge/_TEMPLATE.md", paths)
                self.assertNotIn("skills/operations/institutional-learning/SKILL.md", paths)

    def test_every_adapter_finds_the_checkout_before_it_reads(self) -> None:
        # Claude Code finds project agents by walking up from the working directory, so a session
        # can start below the checkout root. A bare relative path would then miss the rulebook
        # and the agent would refuse all work (Codex review of PR #64).
        for name in EXPECTED:
            with self.subTest(agent=name):
                _, body = split(AGENTS_DIR / f"{name}.md")
                self.assertIn(f"`{FIND_CHECKOUT}`", body)
                self.assertLess(body.index(FIND_CHECKOUT), body.index("from start to finish"))

    def test_no_adapter_copies_rulebook_text(self) -> None:
        rules = shingles(rulebook_text())
        self.assertTrue(rules, "no text read from the rulebook")
        # The plugin's agent copies are adapters too (PR 74 audits: the check covered only .claude/agents).
        for path in [AGENTS_DIR / f"{n}.md" for n in EXPECTED] + [REPO / "plugins" / "weaver-it" / "agents" / f"{n}.md" for n in EXPECTED]:
            with self.subTest(agent=str(path.relative_to(REPO))):
                _, body = split(path)
                copied = sorted(" ".join(run) for run in shingles(body) & rules)
                self.assertEqual(copied, [], "rule text belongs in the package folder, not in the adapter")

    def test_the_copy_check_sees_a_copy(self) -> None:
        # Guard against a comparison that matches nothing and so always passes.
        sentence = next(
            line for line in (RULEBOOK / "SKILL.md").read_text(encoding="utf-8").splitlines()
            if len(words(line)) >= SHINGLE + 4 and not line.startswith(("description:", "#"))
        )
        self.assertTrue(shingles("An adapter that says: " + sentence) & shingles(rulebook_text()))

    def test_adapters_stay_small(self) -> None:
        for name in EXPECTED:
            with self.subTest(agent=name):
                size = (AGENTS_DIR / f"{name}.md").stat().st_size
                self.assertLessEqual(size, MAX_ADAPTER_BYTES, f"{name}.md is {size} bytes")
                # The plugin's copies are adapters too (PR 74 review): the same cap applies.
                plugin_copy = REPO / "plugins" / "weaver-it" / "agents" / f"{name}.md"
                size = plugin_copy.stat().st_size
                self.assertLessEqual(size, MAX_ADAPTER_BYTES, f"plugin {name}.md is {size} bytes")


class WhatTheHostGrants(unittest.TestCase):
    def test_every_agent_has_an_explicit_tool_allowlist_without_connector_tools(self) -> None:
        # With no `tools` line an agent inherits every tool of the session, connectors included.
        for name in EXPECTED:
            with self.subTest(agent=name):
                front, _ = split(AGENTS_DIR / f"{name}.md")
                names = tool_names(front)
                self.assertTrue(names, "no tools allowlist")
                self.assertEqual(sorted(n for n in names if n.startswith("mcp__")), [])

    def test_each_agent_is_granted_only_reviewed_tools(self) -> None:
        # Catches a tool nobody weighed for that agent, and a misspelled name before a run does.
        for name in EXPECTED:
            with self.subTest(agent=name):
                front, _ = split(AGENTS_DIR / f"{name}.md")
                self.assertEqual(sorted(tool_names(front) - REVIEWED_TOOLS[name]), [], "not reviewed for this agent")
                # Plain names only. Claude Code's subagent documentation shows a specifier in `tools`
                # for Agent alone, and says it is ignored for an agent that another agent started.
                # On any other entry it would read as a limit without being documented as one.
                self.assertEqual(sorted(entry for entry in tool_entries(front) if "(" in entry), [])

    def test_no_agent_can_start_or_message_other_agents(self) -> None:
        # Omitting Agent from `tools` is what removes the spawning tool on this host. A type list
        # such as Agent(a, b) is no substitute: Claude Code applies it only to an agent running as
        # the session's own agent and ignores it for an agent that another agent started, which
        # could then start any type, including one that inherits the session's connectors
        # (Codex review of PR #64).
        for name in EXPECTED:
            with self.subTest(agent=name):
                front, _ = split(AGENTS_DIR / f"{name}.md")
                self.assertEqual(sorted(tool_names(front) & REACHES_AGENTS), [])

    def test_only_the_lead_can_invoke_host_skills_and_the_rulebook_wins(self) -> None:
        # With the Skill tool an agent can invoke any project, user or plugin skill the host has:
        # instructions from outside the rulebook, and one marked `context: fork` runs in a new
        # agent. The owner gave the lead that reach (decision 0025) on condition that the rulebook
        # still governs. The reviewer stays without it, so the review lane loads only the rulebook.
        front, _ = split(AGENTS_DIR / f"{REVIEWER}.md")
        self.assertNotIn("Skill", tool_names(front))
        front, body = split(AGENTS_DIR / f"{LEAD}.md")
        self.assertIn("Skill", tool_names(front))
        self.assertIn("never override the rulebook's Boundaries or approvals", body)
        self.assertIn("not an independent reviewer", body)
        # A skill that runs in its own agent counts as a worker dispatch (Codex, PR 74).
        self.assertIn("counted toward the run's dispatch limit", body)
        # A skill can act as it is invoked (fork, embedded commands, allowed-tools): read first (PR 74 review).
        self.assertIn("read a skill's `SKILL.md` before invoking it", body)
        self.assertIn("do not invoke one that declares `context: fork`", body)
        # Skill hooks register on invocation and stay active for the session (Claude Code docs; PR 74 review).
        self.assertIn("declares `context: fork`, `agent`, `hooks`, `allowed-tools` or `disallowed-tools`", body)
        self.assertIn("contains `` !` `` command lines", body)
        # Parity with the rulebook's screen (PR 74 audits: the agent files listed a narrower screen).
        self.assertIn("one you cannot read counts as acting on its own", body)
        self.assertIn("the one that will actually run", body)
        self.assertIn("command lines or ```` ```! ```` blocks, ships its own agents, MCP servers or plugin manifest", body)

    def test_the_reviewer_has_no_file_editing_tools(self) -> None:
        front, _ = split(AGENTS_DIR / f"{REVIEWER}.md")
        self.assertEqual(sorted(tool_names(front) & EDIT_TOOLS), [])

    def test_the_lead_can_edit_files_and_ask_the_user(self) -> None:
        # Otherwise the two agents would be the same agent under two names.
        front, _ = split(AGENTS_DIR / f"{LEAD}.md")
        self.assertTrue({"Edit", "Write", "AskUserQuestion"} <= tool_names(front))

    def test_the_lead_is_told_where_the_review_lane_is(self) -> None:
        _, body = split(AGENTS_DIR / f"{LEAD}.md")
        self.assertIn(f"`{REVIEWER}`", body)

    def test_the_tool_parser_sees_every_kind_of_entry(self) -> None:
        # Guard: a parser that dropped entries would let the checks above pass on anything.
        front = {"tools": "Agent, Read, Agent(a, b), mcp__github__*"}
        self.assertEqual(tool_entries(front), ["Agent", "Read", "Agent(a, b)", "mcp__github__*"])
        self.assertEqual(tool_names(front), {"Agent", "Read", "mcp__github__*"})
        self.assertEqual(tool_names({"tools": "Agent(a, b), Read"}), {"Agent", "Read"})
        self.assertEqual(tool_names({"tools": "Task(a, b), Skill(deploy *), Read"}), {"Task", "Skill", "Read"})
        self.assertEqual(tool_entries({"tools": ["Read", "Bash"]}), ["Read", "Bash"])


if __name__ == "__main__":
    unittest.main()
