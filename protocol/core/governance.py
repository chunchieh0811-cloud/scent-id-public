class Governance:

    @staticmethod
    def can_evolve(registry_entry, match_type: str):
        if registry_entry["locked"]:
            return False

        if match_type != "partial":
            return False

        if registry_entry["evolution_policy"]["auto_evolve"] is False:
            return False

        return False  # default deny-by-design
