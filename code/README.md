# code/

Put all source code, scripts, and configuration files here.

## Suggested layout
```
code/
├── week01/
├── week02/
├── ...
└── final-project/
```

## Guidelines
- One folder per week or assignment (`week05/`, `final-project/`).
- Name files clearly: `week05_port_scanner.py`, not `test2_final_FINAL.py`.
- Add a comment at the top of each file with the author(s) and purpose.
- If your code needs packages, include `requirements.txt` (Python) or `package.json` (Node).
- Explain how to run it in the main [README.md](../README.md#how-to-run).
- **Never** hard-code passwords or API keys – use a `.env` file (it's ignored automatically) and
  commit a `.env.example` with placeholder values instead.
- Don't upload build output, `node_modules/`, virtual environments, or `.exe` files.
