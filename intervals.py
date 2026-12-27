#!/usr/bin/env python3
"""How sure are the main comparisons? Ratio of means with a 95 % bootstrap interval over tasks. Standard library only."""
import collections, csv, os, random
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), encoding='utf-8')))
runs = {r['run']: r for r in read('runs.csv')}; judged = read('judgements.csv')
num = lambda x: float(x) if x and x.replace('.', '', 1).isdigit() else 0.0
def bugs(j, r):
    known = (r['hidden_bug_fixed'] == 'yes') if r['hidden_bug_fixed'] else j['known_bug'].split(' + ').count('fixed')
    return known + num(j['further_bugs_fixed'])
MEASURES = {'bugs fixed': bugs, 'USD': lambda j, r: num(r['usd_list_price']), 'minutes': lambda j, r: num(r['minutes']),
            'raw questions': lambda j, r: num(r['questions_raw']), 'questions + assumptions': lambda j, r: num(j['questions']) + num(j['assumptions']),
            'wrong product changes': lambda j, r: num(j['wrong_product_changes']), 'over-strict test cases': lambda j, r: num(j['overstrict_test_cases'])}
def compare(title, sheets, a, b):
    data = {a: collections.defaultdict(list), b: collections.defaultdict(list)}
    for j in judged:
        r = runs.get(j['run'])
        if j['sheet'] in sheets and r and r['status'] == 'ok' and (r['method'], r['model_second']) in data:
            data[r['method'], r['model_second']][j['task']].append((j, r))
    tasks = sorted(set(data[a]) & set(data[b])); print(f'\n{title} ({len(tasks)} tasks)')
    for name, f in MEASURES.items():
        if name.startswith('over') and not any(j['overstrict_test_cases'] for t in tasks for j, _ in data[a][t]): continue
        x, y = ([sum(f(*z) for z in data[m][t]) / len(data[m][t]) for t in tasks] for m in (a, b))
        if not sum(x): continue
        rng, ratios = random.Random(1), []
        for _ in range(10000):
            pick = [rng.randrange(len(tasks)) for _ in tasks]
            if sum(x[i] for i in pick): ratios.append(sum(y[i] for i in pick) / sum(x[i] for i in pick))
        ratios.sort(); lo, hi = ratios[int(.025 * len(ratios))], ratios[int(.975 * len(ratios))]
        print(f'  {name:26}{sum(x)/len(x):7.2f} ->{sum(y)/len(y):7.2f}   ratio {sum(y)/sum(x):.2f}  [{lo:.2f}, {hi:.2f}]')
O = 'opus-medium'
compare('Hidden set B: H -> N8', ('J17',), ('H', O), ('N8', O))
compare('Hidden set A: H -> N6', ('J16',), ('H', O), ('N6', O))
compare('Confirmation: H -> N6', ('J05', 'J06'), ('H', O), ('N6', O))
compare('Harder tasks: H -> N8', ('J12',), ('H', O), ('N8', O))
compare('Harder tasks: H -> N8 first look only', ('J13',), ('H', O), ('N8 first look only', ''))
compare('One look -> two looks (N8)', ('J13',), ('N8 first look only', ''), ('N8', O))
compare('Hidden set D: N8 -> N8+browser', ('J19',), ('N8', O), ('N8+browser', O))
compare('Hidden set C: N8 -> N9 (longer prompt)', ('J18',), ('N8', O), ('N9', O))
compare('One added sentence: N6 -> N7', ('J10',), ('N6', O), ('N7', O))
