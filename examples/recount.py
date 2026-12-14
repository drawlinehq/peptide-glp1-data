"""Counts three of the report's figures again from the files. Run from the repository root: python3 examples/recount.py"""
import csv, json

report = json.load(open('data/2026/report.json', encoding='utf-8'))
figures = report['figures']

letters = {r['fda_letter_url']: r for r in csv.DictReader(open('data/2026/fda-warning-letters.csv', encoding='utf-8'))}
index = list(csv.DictReader(open('data/2026/evidence-index.csv', encoding='utf-8')))
weak = [r for r in index if r['evidence_level'] in ('Limited evidence', 'Preclinical only', 'No good evidence')]

print('claimed uses graded:', len(index), '(report says', str(figures['index_claims']) + ')')
print('on limited human evidence or less:', len(weak), '(report says', str(figures['index_weak']) + ')')
print('warning letters:', len(letters), '(report says', str(figures['letters_total']) + ')')
for finding in report['findings']:
    print(finding['id'], finding['statement'])
