# Explanation Consistency Audit

[![CI](https://github.com/MonikaDvorackova/explanation-consistency-audit/actions/workflows/ci.yml/badge.svg)](https://github.com/MonikaDvorackova/explanation-consistency-audit/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)

## Overview

Provides metrics for comparing feature attributions across paired inputs and recording deletion-test effects. Connect an explainer adapter (e.g. SHAP or Integrated Gradients) and define semantics-preserving transformations for the target modality.

## Quickstart

```sh
python3 main.py
```

## Verification

```sh
python3 -m unittest discover -v
```

## Scope and limitations

Attribution similarity does not establish faithfulness.

## Portfolio

Part of the [engineering prototype collection](https://github.com/MonikaDvorackova/MonikaDvorackova/blob/main/ENGINEERING.md).
