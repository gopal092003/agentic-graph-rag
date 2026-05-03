# scripts/benchmark.py

import time

from packages.core.orchestrator.retrieval_orchestrator import retrieval_orchestrator

QUERIES = [
    "Who works for CompanyX?",
    "Find employees related to Alice",
    "Show relationships of CompanyX"
]


def run():
    start = time.time()

    for q in QUERIES:
        t0 = time.time()
        result = retrieval_orchestrator.run(q)
        duration = time.time() - t0

        print(f"\nQuery: {q}")
        print(f"Time: {duration:.3f}s")
        print(f"Results: {len(result['results'])}")
        print(f"Confidence: {result['reflection']['confidence']}")

    total = time.time() - start
    print(f"\nTotal time: {total:.3f}s")


if __name__ == "__main__":
    run()