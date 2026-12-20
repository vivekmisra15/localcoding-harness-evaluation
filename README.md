# Local Coding Harness Evaluation

An independent, hands-on evaluation of AI coding harnesses
running against locally hosted language models.

## Objective

Understand how the coding harness influences the performance,
reliability and usability of local AI coding models.

The central question:

How much of the local coding experience is determined by
the model, and how much by the harness?

## Harnesses Under Evaluation

1. Goose
2. OpenAI Codex CLI
3. DeepSeek Harness
4. mini-swe-agent

## Experimental Environment

- Machine: Apple MacBook Pro M2 Pro
- Memory: 16 GB unified memory
- Model runtime: Ollama
- Model: Qwen2.5-Coder 7B
- Quantisation: Q4_K_M
- Context window: 32K

## Evaluation Dimensions

- Responsiveness
- Coding capability
- Tool execution
- Context management
- Reliability
- Usability

## Benchmark Tasks

- Simple repository task
- Multi-file coding task
- Debugging and recovery task

## Repository Structure

- docs/: Methodology, environment and findings
- benchmarks/: Standardised coding tasks
- harnesses/: Individual harness configurations
- scripts/: Benchmark and analysis scripts
- results/: Raw and processed measurements
- logs/: Execution logs

## Status

Project setup in progress. Benchmark results pending.

## Disclaimer

Independent evaluation based on hands-on experiments.
Not an official benchmark or endorsement of the projects evaluated.
