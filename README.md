# AI Evaluation and Safety Lab

Offline checks and optional integrations for Ragas, Promptfoo, Presidio, and DeepEval. Default tests need no API key and do not call a model or transmit data.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
```

Optional libraries are listed in `requirements-integrations.txt`; Promptfoo is a Node CLI configured in `promptfooconfig.yaml`. Provider-backed Ragas/DeepEval runs require a separately configured provider and can incur cost. Consult each tool's current installation and privacy documentation before running:

```bash
python -m safety.presidio_demo --text "Synthetic contact: alex@example.test"
npx promptfoo eval -c promptfooconfig.yaml
```

The Presidio example may require a compatible language model package. The Ragas and DeepEval example modules deliberately expose small adapter functions and require the user to supply data and model configuration.

## Data, safety, and intended use

The fixtures are synthetic and contain no actual personal information. PII detection is probabilistic: missed detections and false positives are possible. Do not treat redaction as a compliance guarantee, and do not submit confidential data to external LLM providers without approval. External integrations, provider behavior, and model-backed scores are not verified by default CI.

## AI-assisted disclosure

Initial code, examples, and documentation were AI-assisted and reviewed against included offline tests. Tests cover local input validation only. The optional Ragas, Promptfoo, Presidio, and DeepEval integrations have not been executed in this environment, and no safety or model-quality claims are made. Review tool versions, privacy settings, and outputs before use.

## License

MIT.
