# Matter-specific privilege screening — local procedure

**Status (2026-10-30):** not yet performed with the firm's client identifiers. Pattern-only scans (CI and this session) are **not** matter-specific screening and do not satisfy the release gate.

## Rules
- Run only on a firm-controlled machine. Never upload the client list, matter names, the screening reports, or privileged documents to GitHub, to research services, or to an AI session.
- Keep the denylist, any allowlist, and every report **outside** the repository. The tool refuses paths inside it.
- Record in the repository only the date, the commit SHAs screened, and CLEAN / FINDINGS per target — never the matched terms.

## Steps
1. **Prepare `~/firm-private/gcde-denylist.txt`.** One term per line. Include:
   - client names and common variants;
   - matter and docket numbers in every format the firm uses;
   - adverse-party names where confidential;
   - the two identifiers from the 2026-10-29 incident.

   Lines starting with `#` are comments.
2. **Optional allowlist.** Create `~/firm-private/gcde-allowlist.txt` for exact public strings that are false positives. These are public appellate citations only, with `binary:` entries for any reviewed binary file.
3. **Fetch every branch:** `git fetch origin`.
4. **Run the screen:**
   ```
   python3 docs/acceptance/2026-10-30/phase2c/local_privilege_screen.py \
     --denylist ~/firm-private/gcde-denylist.txt \
     --report-dir ~/firm-private/gcde-screen-YYYY-MM-DD
   ```
   It screens the working tree and the tip of every local and `origin/*` branch, including the protected release-candidate branch, via `git archive`. Output shows counts per target only.
5. **Review the private reports.** For any FINDINGS, decide the remediation privately. Do not push a fix that quotes the term.
6. **Record the result.** Note date, SHAs and CLEAN/FINDINGS in the release checklist.
7. **History.** Branch tips are screened, but **older commits are not.** If history screening is required, run the same command against each commit SHA in `git rev-list --all`. A small loop over `git archive <sha>` does this.

## Verified behavior of the tool (this session, synthetic data only)
- A synthetic denylist found no matches across all 7 targets.
- A positive control (a known in-repo string used as a stand-in term) reported FINDINGS on the targets that contain it, and CLEAN on the others.
- It refused a denylist located inside the repository (exit 2).
- It refused an empty denylist (exit 2).
