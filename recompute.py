#!/usr/bin/env python3
"""Recomputes the main tables from the CSV files. Standard library only: python3 recompute.py"""
import collections, csv, itertools, os
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), encoding='utf-8')))
runs = {r['run']: r for r in read('runs.csv')}; judged = read('judgements.csv'); bugs = read('bugs.csv')
num = lambda x: float(x or 0)
def label(r):
    return ' / '.join(x for x in (r['method'], r['model_first'], r['model_second']) if x)
def table(title, sheets):
    acc = collections.defaultdict(collections.Counter)
    for j in judged:
        if j['sheet'] not in sheets: continue
        r = runs.get(j['run'])
        if r and r['status'] != 'ok' and 'halted' not in r['status']: continue
        a = acc[label(r) if r else j['run']]; a['n'] += 1
        a['known'] += (r['hidden_bug_fixed'] == 'yes') if r and r['hidden_bug_fixed'] else j['known_bug'].split(' + ').count('fixed') if j['sheet'] in ('J16', 'J17', 'J18', 'J19') else 0
        a['more'] += num(j['further_bugs_fixed']); a['bad'] += num(j['wrong_product_changes']); a['strict'] += num(j['overstrict_test_cases']); a['counted'] += j['overstrict_test_cases'] != ''
        if r: a['tok'] += num(r['weighted_mtokens']); a['usd'] += num(r['usd_list_price']); a['min'] += num(r['minutes']); a['ret'] += num(r['returns']); a['ask'] += num(r['questions_raw'])
    print(f'\n{title}\n{"method":44}{"runs":>5}{"known":>7}{"further":>9}{"fixed/run":>11}{"Mtok/run":>10}{"USD/run":>9}{"min/run":>9}{"returns":>9}{"questions":>11}{"bad edits":>11}{"strict tests":>14}')
    for m, a in sorted(acc.items()):
        n = a['n']; print(f"{m:44}{n:5}{a['known']:7}{a['more']:9.0f}{(a['known']+a['more'])/n:11.2f}{(format(a['tok']/n, '.2f') if a['tok'] else '-'):>10}{(format(a['usd']/n, '.2f') if a['usd'] else '-'):>9}{(format(a['min']/n, '.1f') if a['min'] else '-'):>9}{a['ret']:9.0f}{a['ask']:11.0f}{a['bad']:11.0f}{(format(a['strict'], '.0f') if a['counted'] else 'not counted'):>14}")
table('Confirmation, 13 tasks x 4 passes', ('J05', 'J06'))
table('Models and effort, first look (sheet a)', ('J08a',)); table('Models and effort, first look (sheet b)', ('J08b',))
table('Models and effort, second look (sheet a)', ('J09a',)); table('Models and effort, second look (sheet b)', ('J09b',))
table('Revisions N6, N8 and model mix, 13 tasks', ('J11',)); table('Harder tasks, final', ('J12',)); table('With and without second look', ('J13',))
table('Hidden set A', ('J16',)); table('Hidden set B', ('J17',)); table('Hidden set C', ('J18',)); table('Hidden set D', ('J19',))
table('Second model as second look, first count', ('J14',)); table('Second model as second look, recount', ('J15',))
print('\nHow many different further bugs do k runs on the same task fix? (set C, sum over 12 tasks)')
per = collections.defaultdict(list)
for r in runs.values():
    if r['study'] == 'S13-hidden-set-C': per[r['task']].append(r['run'])
for k in (1, 2, 3, 4):
    total = 0
    for t, rs in per.items():
        cs = list(itertools.combinations(rs, k))
        total += sum(bool(set(c) & set(b['fixed_by'].split())) for c in cs for b in bugs if b['sheet'] == 'J18' and b['task'] == t) / len(cs)
    print(k, round(total, 1))
