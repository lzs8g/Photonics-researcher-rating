# Researcher Rating / 科研评价框架

**Public draft v0.1 · RR V3.2 · RCI V4.0 / V5.0 trial**

A position-aware, evidence-oriented framework for discussing scientific contributions. It separates the value of a research result (RCI) from demonstrated researcher attributes (OVR). Neither score is a validated measurement of a human being. 100 is a historical reference, not a ceiling.

## How to use / 使用

Supply the entire package to a skill-capable agent if its product supports file-based skills. `SKILL.md` is the entry point. In ordinary chats, upload the files and ask the agent to follow the rubric. No automatic installation or web deployment is included.

Example prompt: “Evaluate a researcher using Researcher Rating. Explain the evidence for each attribute, the applicable position, uncertainty and representative-work RCI. Do not speculate about undocumented contributions.”

## Files

- `SKILL.md`: agent instructions.
- `references/rubric.json`: machine-readable attributes, weights and abstract level definitions.
- `references/evaluation.md`: evidence, calibration, attribution and uncertainty rules.
- `scripts/scoring.py`: Python 3.9+ standard-library calculator and arithmetic audit.

## Arithmetic

The following uniform attribute vector is synthetic and does not represent any real researcher.

```sh
python scripts/scoring.py audit
python scripts/scoring.py ovr ENG '{"ORI":80,"PHY":80,"PLT":80,"IMP":80,"CON":80,"TEC":80,"DES":80,"MEA":80}'
python scripts/scoring.py rci 100 85 --version v5_trial
```

## Privacy and limitations

This distribution includes no named researcher ratings, named work scores, personal calibration records, photographs or institutional examples. Its abstract levels are qualitative definitions, not empirical norms. The rubric is experimental; arithmetic tests do not establish validity or inter-rater reliability. Exact original SCI subweights are unavailable; RDI and historical OVR compression remain provisional. Scores should be accompanied by evidence and uncertainty, and should not be used as hiring, tenure or funding decision rules. Avoid publishing personal scores without explicit authorization and careful review. Changes to weights or definitions require versioning. Choose a license before public redistribution.
