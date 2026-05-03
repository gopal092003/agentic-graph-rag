# scripts/test_query.py

from packages.core.orchestrator.retrieval_orchestrator import retrieval_orchestrator

def main():
    query = "Who works for CompanyX?"

    result = retrieval_orchestrator.run(query)

    print("Query:", query)
    print("Results:")
    for r in result["results"]:
        print(r)

    print("Reflection:", result["reflection"])


if __name__ == "__main__":
    main()