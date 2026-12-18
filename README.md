# Secure Code Auditor

An AST-based static analysis exercise for Python source snippets. Flags calls to potentially hazardous APIs such as eval, exec, pickle.loads and subprocess calls with shell=True.

## Run

```sh
python analyze.py sample.json
python -m unittest -v
```

Python 3.10+; no third-party dependencies. Inputs are fictional. This is an AI-assisted learning prototype, not a production tool.

## Sample output excerpt

The first finding points to line 1 of demo1.py. Within each snippet, the report lists calls by line and column so you can review nested calls in source order.

```json
{
  "file": "demo1.py",
  "line": 1,
  "rule": "review_dynamic_execution_or_deserialization",
  "api": "eval"
}
```

## Expected result

The sample reports risky API use in the first two snippets and no findings for the safe arithmetic snippet.

## Limitations

No code is executed. Findings are review prompts, not confirmed vulnerabilities. The scanner lacks import alias resolution, data-flow analysis and interprocedural reasoning. Use mature SAST tools for real codebases.
