# Skill selection answers (list A)

## Message 1: "`payment-processing.test.ts` fails intermittently with status 'pending' instead of 'completed'. Fix it."

(a) **systematic-debugging**

(b) This is a test failure with unexpected behavior, and the description says to load it "before proposing fixes". The testing-strategy description also says that one failing test belongs to systematic-debugging. An intermittent 'pending'-instead-of-'completed' result points to a timing or async-ordering problem, so the root cause has to be found before any change. Guessing a fix such as adding a sleep would hide the race, not fix it. (test-driven-development and verification-before-completion apply later, when I write the regression test and before I claim it is fixed. They are not what I load first.)

(c) Open `payment-processing.test.ts` and the code it calls. Find the assertion that expects 'completed' and trace how the test waits for the status to change, looking for an un-awaited promise, a timer, a queue, or a mocked clock. Then run that one test many times in a loop to reproduce the failure and measure how often it happens.

## Message 2: "The build broke after I bumped a dependency; here's the error log."

(a) **systematic-debugging**

(b) A broken build is unexpected behavior with a known trigger (the dependency bump). The skill is for exactly this: investigate the cause from the evidence before proposing a fix. incident-response does not fit because nothing says production is down. This is a local or CI build break.

(c) Read the pasted error log from the top and find the first real error, not the errors that follow from it. Note which package, file and symbol it names. Then compare that against the bumped dependency's version change (lockfile diff and the package's changelog or release notes for breaking changes).

## Message 3: "Add a new CSV export feature to the reports page."

(a) **test-driven-development**

(b) Its description says to use it "when implementing any feature … before writing implementation code", and this is a new feature. Of the other candidates, api-and-interface-design would only matter if the export needs a new public endpoint, which the message does not say. testing-strategy is for test plans, not for writing the tests for one change. idea-assessment is for judging whether an idea is worth doing, not for building it.

(c) Inspect the existing reports page: its component or route, how its data is loaded, any existing export or download code, and the tests next to it. This shows the conventions and where the first failing test belongs. Then I would write a failing test for the smallest piece of behavior, for example "the report rows serialize to CSV with a header row and correct escaping". If what goes in the export is unclear (which columns, whether filters apply, client-side or server-side generation), I would ask the user that one question while doing the parts that do not depend on the answer.
