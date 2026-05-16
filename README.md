# QUBO Solver (Annealing)

Solve a QUBO optimization problem via quantum/simulated annealing.

## Provenance

This algorithm was ported from the in-image builtin registry in
`vortex-common/vortex_common/algorithm_executor.py` during the
M-DoD-B (Migration Done) phase. The algorithm itself is unchanged;
it now lives in this standalone repo so it ingests through the
canonical catalog sync pipeline (algorithm.json + template.py at a
pinned commit), like every other algorithm.

## Input

```json
{
  "type": "object",
  "required": [
    "qubo"
  ],
  "properties": {
    "qubo": {
      "type": "object",
      "description": "QUBO matrix as {\"(i,j)\": value}"
    },
    "num_reads": {
      "type": "number",
      "description": "Number of samples (default 1000)"
    }
  }
}
```

## Output

```json
{
  "type": "object",
  "properties": {
    "best_solution": {
      "type": "object"
    },
    "best_energy": {
      "type": "number"
    },
    "samples": {
      "type": "array"
    }
  }
}
```

## License

Apache-2.0 — see [LICENSE](./LICENSE).
