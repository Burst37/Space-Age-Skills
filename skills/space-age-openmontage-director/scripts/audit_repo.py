#!/usr/bin/env python3
"""Read-only static inventory; no imports of upstream adapters or network calls."""
import argparse, ast, json, subprocess
from pathlib import Path

def audit(root):
    root=Path(root).resolve()
    if not (root/'AGENT_GUIDE.md').is_file():
        raise ValueError('Not an OpenMontage checkout: AGENT_GUIDE.md missing')
    rev=subprocess.run(['git','-C',str(root),'rev-parse','HEAD'],capture_output=True,text=True,timeout=10)
    tools=[]; errors=[]
    for p in sorted((root/'tools').rglob('*.py')):
        try:
            tree=ast.parse(p.read_text(encoding='utf-8'))
            for node in ast.walk(tree):
                if isinstance(node,ast.ClassDef) and any(isinstance(b,ast.Name) and b.id=='BaseTool' for b in node.bases):
                    tools.append({'class':node.name,'path':str(p.relative_to(root))})
        except (SyntaxError,UnicodeError,OSError) as e:
            errors.append({'path':str(p.relative_to(root)),'error':str(e)})
    return {'revision':rev.stdout.strip() if rev.returncode==0 else 'unknown',
            'manifests':[p.name for p in sorted((root/'pipeline_defs').glob('*.yaml'))],
            'direct_base_tool_classes':len(tools),'tool_classes':tools,
            'layer2_markdown_files':len(list((root/'skills').rglob('*.md'))),
            'layer3_markdown_files':len(list((root/'.agents/skills').rglob('*.md'))),
            'test_python_files':len(list((root/'tests').rglob('test_*.py'))),
            'parse_errors':errors,'scope':'static inventory; not runtime availability or successful provider execution'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root');a=p.parse_args()
    try: print(json.dumps(audit(a.root),indent=2))
    except (ValueError,OSError,subprocess.SubprocessError) as e:
        print(json.dumps({'error':str(e)}));raise SystemExit(2)
