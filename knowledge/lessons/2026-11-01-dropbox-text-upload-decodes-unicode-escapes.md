# Lesson: The Dropbox connector's text-file tool turns literal `\uXXXX` text into characters

- **Date:** 2026-11-01
- **Scope:** technology: Dropbox connector (`create_file`, as available in Claude sessions on 2026-11-01)
- **Status:** verified
- **Source:** B-045 storage batch ([foundation/INTEGRATIONS.md](../../foundation/INTEGRATIONS.md), Dropbox current state)

## What happened

While storing skill packages, files whose text contains literal escape sequences such as `\u00b9` did not arrive byte-for-byte: each `\uXXXX` sequence was stored as the character it stands for. One package (`security-audit`, four JavaScript files) could not be stored correctly as a result.

## Evidence

- **Verified:** a note written in one call, whose text contained the literal sequences `\u00b9`, `\u00b2`, `\u00b3`, was stored 12 bytes shorter than its source (1267 instead of 1279). The stored content hash equals the hash of the source with each `\uXXXX` replaced by its character, computed locally before checking.
- **Verified:** the same text written to a local file through Claude's own file tool kept the literal sequences, so the change happens on the Dropbox upload path.
- **Verified:** other backslash sequences survive: stored files containing literal `\n`, `\"`, `\\`, `\/`, and `\(` matched their source hashes.

## What to do differently

- Before storing a file through this tool, search it for `\u` followed by four hex digits (`grep -n '\\u[0-9a-fA-F]\{4\}'`). Do not upload such files this way; use a byte-preserving route (a binary-capable upload, or the owner copying the file), and record the file as not yet stored.
- Always compare each stored file's Dropbox content hash with the source; a reported success is not evidence of byte equality.

## Limits and contrary evidence

Observed with one connector version on one day. Whether `\U` or other escape forms are also decoded was not tested (no test writes were authorized).
