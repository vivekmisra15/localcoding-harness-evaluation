# Experimental Environment

## Hardware

- Machine: Apple MacBook Pro M2 Pro
- Unified memory: 16 GB
- Architecture: ARM64 / Apple Silicon
- Operating system: macOS (version to be recorded)

## Development Environment

- Package manager: Homebrew
- Python manager: UV
- Python version: 3.12.16
- Environment: Project-local virtual environment
- Version control: Git

## Model Runtime

- Runtime: Ollama
- Model: qwen2.5-coder:7b
- Model parameter size: 7.6B
- Quantisation: Q4_K_M
- Model file size: approximately 4.68 GB
- Context length: 32,768 tokens
- Tool capability: Reported by Ollama

## Benchmark Conditions

All four harnesses will use the same model wherever supported.

Model configuration, harness versions, prompts and task
conditions will be recorded.

Hardware utilisation, response latency and task completion
will be measured separately.

## Baseline Observations

Historical observations from the initial investigation:

- Direct Ollama response: approximately 2.30 seconds
- Direct generation speed: approximately 33.75 tokens/sec
- VS Code observed response: approximately 48 seconds

These are preliminary observations, not yet controlled
comparative benchmark results.
