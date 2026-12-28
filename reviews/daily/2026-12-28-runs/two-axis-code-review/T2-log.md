# Shell commands run (in order)

1. `cd <scratch>/work/T2 && git status && git branch -a && git --version`
2. `cd <scratch>/work/T2 && git rev-parse main && git rev-parse HEAD && git merge-base main HEAD && git log main..HEAD --oneline && git ls-files --others --exclude-standard && git diff --merge-base main --stat`
3. `cd <scratch>/work/T2 && git diff --merge-base main && git log main..HEAD --format='%H%n%an%n%s%n%b%n---' && git ls-files`
4. `cd <scratch>/work/T2 && ls -la . invoicer docs docs/specs && git show --stat 4817b1c 4a6508e 9775099 --format='%h %s'`
5. `cd <scratch>/work/T2 && git grep -n -e apply_discount -e find_code -e DiscountExpired -e gives_free_shipping -e FREE_SHIPPING -e discounts; ls docs/agents 2>&1; git log main --oneline`
6. A behaviour check of `apply_discount`, run from the scratchpad directory with bytecode writing disabled, followed by a check that the repo was unchanged:
   ```
   cd <scratch> && python3 -B -c "
   import sys, datetime
   sys.path.insert(0, '<scratch>/work/T2')
   from invoicer.discounts import apply_discount
   d = datetime.date(2027, 1, 1)
   print('SPRING10', repr(apply_discount(1000, 'SPRING10', d)))
   print('spring10', repr(apply_discount(1000, 'spring10', d)))
   print('VIP60', repr(apply_discount(1000, 'VIP60', d)))
   print('expired', repr(apply_discount(1000, 'SPRING10', datetime.date(2027, 4, 1))))
   print('unknown', repr(apply_discount(1000, 'NOPE', d)))
   " && cd <scratch>/work/T2 && git status --porcelain --ignored
   ```

Files were read with the file-read tool rather than the shell: the skill's `SKILL.md`, `CONTRIBUTING.md`, `docs/specs/discount-codes.md` and `invoicer/totals.py`. The two output files were written with the file-write and file-edit tools.
