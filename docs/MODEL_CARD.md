# Model / ranking card

## System type
Rule-based, explainable research prioritisation heuristic. No trained machine-learning model is used in this release.

## Inputs
Open Targets target–disease association score and number of per-datasource scores returned for each association.

## Output
A sorting score normalised using configuration weights and a component explanation. Default weights are 0.70 association and 0.30 evidence coverage in code.

## Intended use
Exploratory browsing and triage of public target–disease association records for literature review. Not for clinical use, target validation, or investment decisions.

## Limitations
No prospective validation, calibration, external benchmark, fairness audit, causal inference, or evaluation against experimentally confirmed targets is included. Coverage count does not measure evidence quality.
