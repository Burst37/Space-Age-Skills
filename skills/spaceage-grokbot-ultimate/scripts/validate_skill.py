#!/usr/bin/env python3
from pathlib import Path
import json, re, sys
root = Path(__file__).resolve().parents[1]
skill = (root / 'SKILL.md').read_text()
errors=[]
if not skill.startswith('---\n'): errors.append('missing YAML frontmatter')
for key in ['name:', 'description:', 'user-invocable:']:
    if key not in skill.split('---',2)[1]: errors.append(f'missing {key}')
if len(skill.splitlines()) > 500: errors.append('SKILL.md exceeds 500 lines')
for f in ['evals/evals.json','evals/trigger-evals.json']:
    try: json.loads((root/f).read_text())
    except Exception as e: errors.append(f'{f}: {e}')
refs = re.findall(r'`((?:references|playbooks|templates|evals)/[^`]+)`', skill)
for r in refs:
    if not (root/r).exists(): errors.append(f'missing referenced file: {r}')
print(f'SKILL lines: {len(skill.splitlines())}')
print(f'Referenced resources checked: {len(set(refs))}')
if errors:
    print('FAIL')
    for e in errors: print('-',e)
    sys.exit(1)
print('PASS')
