# agent-permission-proxy

A dependency-free, simulation-only policy evaluator for AI agent file, network, and shell tool requests.

## Quick start

```bash
python policy.py request.json policy.json
```

Policies declare allowed path prefixes, network domains, and shell command names. Requests are evaluated as allow, deny, or approval-required; requests marked high risk always require approval. The tool never executes the requested action.

## Test

```bash
python -m unittest discover -v
```

## License

MIT.
