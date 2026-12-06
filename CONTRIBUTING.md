# Contributing

Thanks for helping make AI systems safer to run! Contributions of every size are welcome.

## Good contributions

- **A new lab or test case**: a failure mode you have seen in production (replayed approval,
  cross-tenant retrieval, prompt injection through a document, runaway cost), with a
  deterministic test that shows the control working and failing.
- **Corrections** to explanations, numbers or links.
- **Translations** of the module READMEs.
- **New role paths** in the README.

## Ground rules

- Labs run **offline**: no API keys, cloud accounts or model downloads in the default path.
  Anything that needs a live service must be optional and clearly labelled.
- Replace the model with an explicit proposal so the safety boundary can be tested
  deterministically.
- Every behaviour change has a test; `python -m unittest -v` and, for Java,
  `java java_ai/PolicyGateway.java` must pass.
- State the limits of each example honestly. Never include credentials or customer data.

## Pull requests

Fork the repository, create a branch, add your change with tests, and open a pull request
that explains the failure mode, the control and how you tested it. For larger modules,
open an [issue](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/issues) first.
