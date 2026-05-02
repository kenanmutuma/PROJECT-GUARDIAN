from rules import RULES

def detect_drift(spec_text, impl_text):

    findings = []

    for rule in RULES:

        requirement = rule["requirement"]

        if requirement in spec_text and requirement not in impl_text:

            findings.append({
                "issue": requirement,
                "severity": rule["severity"],
                "compliance": rule["compliance"],
                "status": "FAIL"
            })

    return findings