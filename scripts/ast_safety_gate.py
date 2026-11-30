import ast
import glob
import sys

ALLOWED = {'ast', 'glob', 'json', 're', 'sys', 'datetime', 'math'}

# Scan every script in scripts/ (tests are not scanned) for imports outside ALLOWED.
bad = {}
for path in glob.glob('scripts/*.py'):
    with open(path, encoding='utf8') as f:
        tree = ast.parse(f.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = [a.name.split('.')[0] for a in node.names]
        elif isinstance(node, ast.ImportFrom) and node.module:
            names = [node.module.split('.')[0]]
        else:
            continue

        for name in names:
            if name not in ALLOWED:
                bad.setdefault(path, set()).add(name)

if bad:
    for path, names in bad.items():
        print('AST ALERT in ' + path + ', blocked: ' + ', '.join(sorted(names)))
    sys.exit(1)

print('AST PASSED')
