# Log: two-axis review of T1 ("Review since main")

## Shell commands, in order

1. `ls -la <scratch>/sk/two-axis-code-review/`
2. `ls -la <scratch>/sk/two-axis-code-review/agents/; cat <scratch>/sk/two-axis-code-review/agents/*`
3. `cd <scratch>/work/T1 && git --version && git status && git branch -a && git rev-parse main && git rev-parse HEAD`
4. `cd <scratch>/work/T1 && git log main..HEAD --format='%H %s%n%b' && echo ---STAT--- && git diff --merge-base main --stat && echo ---UNTRACKED--- && git ls-files --others --exclude-standard && echo ---FILES--- && git ls-files`
5. `cd <scratch>/work/T1 && git diff --merge-base main && echo ---LOG--- && git log main..HEAD --oneline && git log --oneline --all && ls -la docs docs/*`
6. `cd <scratch>/work/T1 && git log --graph --all --oneline --decorate && git merge-base main HEAD && git diff main HEAD --stat`
7. `cd <scratch>/work/T1 && for f in CONTRIBUTING.md docs/specs/discount-codes.md invoicer/totals.py invoicer/errors.py; do echo "=== $f"; cat "$f"; done; ls -la; ls -la invoicer; git show --stat 4817b1c 4a6508e 9775099 | head -60`
8. The command below exercised `apply_discount` from outside the repo, with bytecode writing off, then confirmed the repo was unchanged and grepped for callers:
   ```
   cd <scratch> && python3 -B -c '
   import sys, datetime; sys.path.insert(0, "work/T1")
   from invoicer import discounts as d, totals as t
   print("SPRING10 on 10000 ->", repr(d.apply_discount(10000, "SPRING10", datetime.date(2027,1,1))))
   print("spring10 on 10000 ->", repr(d.apply_discount(10000, "spring10", datetime.date(2027,1,1))))
   print("SPRING10 expired ->", repr(d.apply_discount(10000, "SPRING10", datetime.date(2027,4,1))))
   print("VIP60 on 10000 ->", repr(d.apply_discount(10000, "VIP60", datetime.date(2027,1,1))))
   print("SPRING10 on 999 ->", repr(d.apply_discount(999, "SPRING10", datetime.date(2027,1,1))))
   ' ; cd work/T1 && git status --porcelain --ignored && grep -rn "apply_discount\|gives_free_shipping\|DiscountExpired\|find_code" --include=*.py .
   ```

I also used tools that are not shell commands: Read on the skill's `SKILL.md`, and a ToolSearch for a sub-agent tool, which found none. I wrote the two output files with the Write tool.

## Sub-agents

I spawned none. The task said the host supports sub-agents through an Agent tool, but this session had no such tool: it was not in the tool list, and a ToolSearch for one found only task-list tools and unrelated services. So I followed the skill's sequential fallback (step 4). I wrote the Standards review first, then the Spec review against the same diff and spec, in one context. The report is headed "Mode: sequential in a single context; the axes were not isolated and this is not independent review." I wrote no sub-agent prompts.
