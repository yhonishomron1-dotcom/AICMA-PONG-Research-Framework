# AICMA-PONG

**Artificial Intelligence Circular Memory Architecture: Pong-inspired associative retrieval demonstrator**

**Research status:** Prototype, synthetic data only. **Author concept:** Yhoni D. Shomron (2026).

## Hypothesis

Two alternating retrieval/interpretation agents with bounded associative expansion may improve useful memory retrieval compared with sequential or fixed-exchange baselines. Faster modelled exchange does **not** imply faster physical execution or higher accuracy.

## Architecture

- **Paddle A:** selects candidate memories from a frontier.
- **Paddle B:** ranks candidate associations using weighted graph edges.
- **Shared memory:** a synthetic, labelled network of related memories.
- **Hybrid expansion:** D processes multiple frontier nodes per exchange.
- **Feedback:** relevant discoveries contribute to an assumed adaptive latency model.
- **Safeguards:** bounded node budget, maximum rounds, duplicate tracking, convergence stopping and minimum latency.

The current prototype models these stages sequentially. It does **not** contain trained LLM agents, actual multiprocessing, persistent SQLite storage, or online learning. Those are proposed extensions.

## Experimental models

| Model | Method |
| --- | --- |
| A | Sequential FIFO graph retrieval, fixed exchange latency |
| B | Alternating retrieval/ranking, fixed exchange latency |
| C | Alternating retrieval/ranking, adaptive modelled latency |
| D | Adaptive latency plus bounded associative expansion |

A, B, C and D share the same generated graph, query and unique-memory budget within each matched comparison.

## Mathematical model

Let `I_n` be the number of relevant memories discovered by exchange `n`:

`t_n = t_min + (t_0 - t_min)/(1 + alpha * I_n)`

This is a **hypothesised latency function**, not an empirical hardware law. Its cumulative sum is reported separately from measured wall time. The floor `t_min > 0` prevents infinite acceleration.

## Metrics

- Precision = relevant retrieved / all retrieved.
- Recall = relevant retrieved / total relevant in synthetic ground truth.
- Duplicates = repeated neighbor visits.
- Rounds = exchange iterations.
- Modelled latency = cumulative hypothetical per-exchange time.
- Wall seconds = observed Python execution time, noisy and not a benchmark.

## Run

Python 3.9+ standard library only:

```bash
python run_experiment.py
python -m unittest discover -s tests -v
```

The experiment creates `results.csv` using ten seeds, five queries per seed and four matched models. No real cybersecurity or personal data are used.

## Scientific limitations

1. Synthetic graph edge weights are intentionally correlated with topic labels, making ranked retrieval advantageous by design.
2. A and B may differ in retrieval order; C changes only the **modelled** latency, not actual CPU scheduling.
3. No evidence yet of improved reasoning, real-world memory quality or exponential computational acceleration.
4. The budget limits unique memories, not total edge examinations. Duplicate counts can grow with graph density.
5. Timing comparisons require repeated benchmarks, controlled hardware and uncertainty estimates.
6. Future work: SQLite provenance and rollback, actual asynchronous workers, graph updates, memory poisoning tests, matched-seed confidence intervals, ablation studies and held-out graph families.

## Licence and ownership

Copyright © 2026 Yhoni D. Shomron. All Rights Reserved. The research concept is attributed to Yhoni D. Shomron. No reuse licence is granted for the original project materials by this notice. Third-party rights, if any, remain unaffected.
