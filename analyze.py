"""Inspect Python AST for potentially unsafe API calls."""
import ast

def name(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return name(node.value) + "." + node.attr
    return ""

def analyze(snippets):
    findings = []
    for snippet in snippets:
        try:
            tree = ast.parse(snippet["source"])
        except SyntaxError as exc:
            findings.append({"file":snippet["file"],"line":exc.lineno,"rule":"parse_error"})
            continue
        calls = sorted((n for n in ast.walk(tree) if isinstance(n, ast.Call)),
                       key=lambda n: (n.lineno, n.col_offset))
        for node in calls:
            target = name(node.func)
            rule = None
            if target in {"eval","exec","pickle.loads","pickle.load"}:
                rule = "review_dynamic_execution_or_deserialization"
            elif target.startswith("subprocess.") and any(k.arg == "shell" and isinstance(k.value,ast.Constant) and k.value.value is True for k in node.keywords):
                rule = "review_shell_execution"
            if rule:
                findings.append({"file":snippet["file"],"line":node.lineno,"rule":rule,"api":target})
    return findings

if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as handle:
        print(json.dumps(analyze(json.load(handle)), indent=2))
