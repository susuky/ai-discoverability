"""Recompute anonymous pairwise preferences from the preserved first judgments."""
import json
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parent
read = lambda p: json.loads(p.read_text())
identity = read(root / 'identity-reveal.json')
original = read(root / 'results.json')
comparisons = []
functional = []
for case in original['cases']:
    name = case['case']
    judgment = read(root / 'reviews' / (name + '-first-judgments.json'))
    positions = {alias: index for index, rank in enumerate(judgment['order']) for alias in rank}
    aliases = {row['condition']: row['alias'] for row in identity if row['case'] == name}
    outcomes = {}
    for against in ('release', 'no-skill'):
        a, b = positions[aliases['candidate']], positions[aliases[against]]
        outcomes[against] = 'win' if a < b else 'tie' if a == b else 'loss'
    comparisons.append({'case': name, 'outcomes': outcomes})
    functional.append(next(row['functionalGate'] for row in judgment['assessments'] if row['alias'] == aliases['candidate']))
results = {}
for against in ('release', 'no-skill'):
    count = Counter(row['outcomes'][against] for row in comparisons)
    n = len(comparisons)
    results[against] = {'wins': count['win'], 'ties': count['tie'], 'losses': count['loss'], 'comparisons': n, 'rate': count['win'] / n if n else None, 'requiredWins': 2, 'passed': count['win'] >= 2}
assert results == original['candidateComparisons']
assert all(value == 'passed' for value in functional) == original['candidateFunctionalGate']
assert all(row['actualTokens'] is None and row['costUSD'] is None for row in original['deliveries'])
for row in original['deliveries']:
    delivery = read(root / row['delivery'])
    actual = next((delivery[k] for k in ('observedWorkingSeconds', 'working_seconds', 'elapsed_seconds') if isinstance(delivery.get(k), (int, float))), None)
    assert row['observedWorkingSeconds'] == actual
print(json.dumps({'candidateComparisons': results, 'candidateFunctionalGate': all(value == 'passed' for value in functional), 'actualTokens': None, 'costUSD': None, 'matchesPublishedResults': True}, ensure_ascii=False, indent=2))
