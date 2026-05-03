# scripts/migrate_ontology.py

from packages.ontology.evolution import ontology_evolution
from packages.ontology.migration import ontology_migration

def main():
    old_ontology = {
        "entities": [{"name": "Person"}],
        "relationships": []
    }

    new_ontology = {
        "entities": [{"name": "Person"}, {"name": "Company"}],
        "relationships": []
    }

    changes = ontology_evolution.detect_changes(old_ontology, new_ontology)

    print("Detected changes:", changes)

    if ontology_evolution.needs_migration(changes):
        ontology_migration.apply(changes)
        print("Migration applied")
    else:
        print("No migration needed")


if __name__ == "__main__":
    main()