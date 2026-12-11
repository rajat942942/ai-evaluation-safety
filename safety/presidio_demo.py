"""Optional local Presidio redaction demonstration."""

import argparse


def redact(text: str) -> str:
    try:
        from presidio_analyzer import AnalyzerEngine
        from presidio_anonymizer import AnonymizerEngine
    except ImportError as exc:
        raise RuntimeError(
            "Install requirements-integrations.txt to use the Presidio adapter"
        ) from exc
    results = AnalyzerEngine().analyze(text=text, language="en")
    return AnonymizerEngine().anonymize(text=text, analyzer_results=results).text


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text", required=True)
    print(redact(parser.parse_args().text))
