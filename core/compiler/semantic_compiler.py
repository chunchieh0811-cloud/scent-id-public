# ==========================================
# Scent-ID Semantic Compiler
# CANONICAL SID VERSION v1.0
# ==========================================

import sys
import os
import hashlib

# ==========================================
# 🔥 強制專案 root（唯一穩定解）
# ==========================================
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# ==========================================
# Semantic Registry
# ==========================================
from security.semantic_registry import SEMANTIC_RULES_V1


class ScentOntologyCompiler:

    def __init__(self, registry=SEMANTIC_RULES_V1):
        self.registry = registry

    # --------------------------
    # 1. Tokenizer
    # Canonical deterministic ordering
    # --------------------------
    def tokenize(self, text):

        if not text:
            return []

        # normalize
        tokens = [
            t.strip().lower()
            for t in text.split(",")
        ]

        # remove empty
        tokens = [t for t in tokens if t]

        # canonical ordering
        tokens = sorted(tokens)

        return tokens

    # --------------------------
    # 2. IR Builder
    # --------------------------
    def build_ir(self, tokens):

        canonical = "|".join(tokens) if tokens else ""

        return {
            "ir_version": "SLS-IR-v1",

            "tokens": tokens,

            "token_count": len(tokens),

            # deterministic fingerprint
            "fingerprint": hashlib.sha256(
                canonical.encode("utf-8")
            ).hexdigest() if canonical else None
        }

    # --------------------------
    # 3. Ontology Mapping
    # --------------------------
    def map_ontology(self, ir):

        tokens = ir["tokens"]

        concepts = []

        for token in tokens:

            matched = False

            for family, rule in self.registry.items():

                if token in rule["keywords"]:

                    concepts.append({
                        "concept": family,
                        "token": token,
                        "mood": rule["attributes"].get("mood", []),
                        "style": rule["attributes"].get("style", "standard")
                    })

                    matched = True
                    break

            if not matched:

                concepts.append({
                    "concept": "concept.unknown",
                    "token": token,
                    "mood": [],
                    "style": "raw"
                })

        return {
            "concept_version": "SLS-CONCEPT-v1",
            "node_count": len(concepts),
            "nodes": concepts
        }

    # --------------------------
    # 4. Schema Compiler
    # --------------------------
    def compile_schema(self, concept_graph):

        nodes = concept_graph["nodes"]

        families = {}
        moods = []
        styles = []

        for n in nodes:

            fam = n["concept"]

            families[fam] = families.get(fam, 0) + 1

            moods.extend(n["mood"])

            styles.append(n["style"])

        dominant_family = (
            max(families.items(), key=lambda x: x[1])[0]
            if families else "unknown"
        )

        return {
            "schema_version": "v2.1",

            "family": dominant_family,

            "attributes": {
                "mood": list(set(moods)),
                "style": styles[0] if styles else "standard",
                "intensity": min(1.0, len(nodes) * 0.2)
            }
        }

    # --------------------------
    # 5. Full Pipeline
    # --------------------------
    def compile(self, scent_text):

        tokens = self.tokenize(scent_text)

        ir = self.build_ir(tokens)

        concepts = self.map_ontology(ir)

        schema = self.compile_schema(concepts)

        return {
            "ir_trace": ir,
            "concept_graph": concepts,
            "fields": schema
        }