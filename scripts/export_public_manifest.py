"""Genera un manifest reducido de un proyecto dbt upstream con solo sus modelos públicos.

dbt-loom inyecta todos los nodos del manifest; los modelos protegidos que dependen de
funciones rompen el grafo, así que se conservan solo los públicos y sin dependencias.

Uso: python scripts/export_public_manifest.py [ruta_manifest_origen] [ruta_destino]
"""
import json
import sys
from pathlib import Path

source = Path(sys.argv[1] if len(sys.argv) > 1 else "../DBT-PRUEBA/target/manifest.json")
target = Path(sys.argv[2] if len(sys.argv) > 2 else "loom/curso_manifest.json")

manifest = json.loads(source.read_text())
manifest["nodes"] = {
    unique_id: {**node, "depends_on": {"macros": [], "nodes": []}}
    for unique_id, node in manifest["nodes"].items()
    if node["resource_type"] == "model" and node.get("access") == "public"
}
manifest["functions"] = {}

target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(json.dumps(manifest))
print(f"{len(manifest['nodes'])} modelos públicos exportados a {target}")
