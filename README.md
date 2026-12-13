# Secure Code Auditor

An AST-based static analysis exercise for Python source snippets. Flags calls to potentially hazardous APIs such as eval, exec, pickle.loads and subprocess calls with shell=True.

## Run

```sh
python analyze.py sample.json
python -m unittest -v
```

Python 3.10+; no third-party dependencies. Inputs are fictional. This is an AI-assisted learning prototype, not a production tool.

## Expected result

The sample reports risky API use in the first two snippets and no findings for the safe arithmetic snippet.

## Limitations

No code is executed. Findings are review prompts, not confirmed vulnerabilities. The scanner lacks import alias resolution, data-flow analysis and interprocedural reasoning. Use mature SAST tools for real codebases.
