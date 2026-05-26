class SemanticEngine:

    def classify(self, scent):
        return {
            "category": "woody",
            "emotion": "calm"
        }

if __name__ == "__main__":
    engine = SemanticEngine()
    print(engine.classify("sample"))
