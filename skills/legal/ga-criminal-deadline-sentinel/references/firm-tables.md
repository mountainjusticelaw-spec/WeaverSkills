# Firm tables the Sentinel needs

The firm builds and maintains these. They hold public court information only, never client data. Blank templates are in `assets/`.

## Court term calendar — `court_terms.csv`

Required for every speedy trial computation. One row per term, per court, per county, taken from the court's **published** term calendar or term order.

| Column | Meaning |
|---|---|
| county | County name as entered in the matter's County field |
| court | Court name as entered in the matter's Court field (for example `State Court`, `Superior Court`) |
| term_name | The court's name for the term (for example `January Term 2027`) |
| start_date | First day of the term, YYYY-MM-DD |
| regular | `yes` for a regular term, `no` for a special or adjourned term (skipped when finding "the next succeeding regular term") |
| source_url | Where the term date was taken from |
| term_type | Optional: `civil`, `criminal` or `both`, as the court's term order designates it. Required for a misdemeanor speedy trial clock (O.C.G.A. § 17-7-170(b) excludes civil terms); without it the script stops that clock |

A term ends the day before the next listed term in the same court starts, so always list at least the term after the last one you need. The script stops when a term has no successor.

## Holiday list — `holidays.csv`

Required for holiday rolls under O.C.G.A. § 1-3-1(d)(3). Without it the script still rolls weekends and prints a warning.

| Column | Meaning |
|---|---|
| date | YYYY-MM-DD |
| name | Holiday or closure name |
| source | The § 1-4-1 holiday list for the year, or the court or Supreme Court order closing courts |

Add court closure orders (weather, emergency) as they are issued, with the order as the source.

## Circuit standing orders

Keep each circuit's criminal motions standing order in the matter template folder or the Clio Work skill's assets. The Sentinel reports the statutory motions date; the attorney applies any stricter standing-order date.

## Facts file

`ga_deadlines.py --facts` takes a JSON file whose keys are listed in the script's header. See `assets/example_facts.json` (synthetic).
