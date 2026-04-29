class ConfidenceRouter:

    def choose(self, rule_conf, llm_conf):

        if rule_conf > 0.85:
            return "rule"

        if llm_conf > 0.6:
            return "llm"

        return "llm"
