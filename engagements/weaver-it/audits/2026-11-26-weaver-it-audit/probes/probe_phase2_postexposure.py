"""PHASE 2 FOLLOW-UP, written AFTER reading the earlier register (not independent of it).
Checks V01R-003: character-based length and lone surrogates."""
import sys, pathlib, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'pkg' / 'weaver-it' / 'scripts'))
import kernel as k
T = {'principal': 'synthetic-a', 'workspace': 'test', 'generation': 1}
R = lambda **kw: {'ticket': dict(T), 'agent': 'engineering', 'status': 'complete', 'evidence': ['e'], 'summary': 'ok', 'unknowns': [], **kw}
out = {}
out['P2-01 lone surrogate summary accepted'] = k.accept_result(T, T, R(summary='\ud800'), 'engineering')
try: json.dumps('\ud800', ensure_ascii=False).encode('utf-8'); out['P2-01b utf-8 encode of accepted summary'] = 'ok'
except UnicodeEncodeError as e: out['P2-01b utf-8 encode of accepted summary'] = f'UnicodeEncodeError'
s = '\U0001F600' * 8000
out['P2-02 8000 x 4-byte chars accepted'] = k.accept_result(T, T, R(summary=s), 'engineering')
out['P2-02b encoded bytes'] = len(s.encode('utf-8'))
out['P2-03 lone surrogate principal in authorize'] = k.authorize({**T, 'principal': '\udfff'}, {**T, 'principal': '\udfff'},
    {'tool': 't', 'target': 'x', 'environment': 'e', 'effect': 'read', 'payload_sha256': 'a' * 64}, [{'tool': 't', 'target': 'x', 'environment': 'e', 'effect': 'read'}], None, 0)
for kk, v in out.items(): print(kk, '=>', v)
