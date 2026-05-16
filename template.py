"""Ported from the in-image builtin registry (was added during
the enrichment phase; this file finishes the migration to a standalone
openqc-io/algo-* repo so the algorithm lives in the catalog like every
other one).

Sandbox: no imports — all logic is pure dict construction on Python
built-ins. See vortex_common.algorithm_executor.validate_template_ast
for the full rule set.
"""


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        backend = ctx.get("backend", "auto") if isinstance(ctx, dict) else "auto"
        return {
            "type": "annealing",
            "backend_id": backend if backend != "auto" else "vortex-annealing-sim",
            "provider": "vortex",
            "annealing_config": {
                "problem_type": "qubo",
                "qubo": input_data["qubo"],
                "num_reads": input_data.get("num_reads", 1000),
            },
        }

    def interpret(self, raw_result, input_data):
        result = raw_result
        return {
            "best_solution": result.get("best_sample", {}),
            "best_energy": result.get("best_energy"),
            "total_reads": result.get("total_reads", 0),
            "num_variables": result.get("num_variables", 0),
        }
