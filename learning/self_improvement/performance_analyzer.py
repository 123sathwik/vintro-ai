class PerformanceAnalyzer:
    """
    Analyzes response quality metrics to identify operational issues.
    """
    def analyze(self, accuracy, hallucination_score):
        """
        Detects issues based on accuracy and hallucination metrics.
        """
        issues = []
        if accuracy < 0.7:
            issues.append("low_accuracy")
        if hallucination_score < 0.6:
            issues.append("possible_hallucination")
        return issues
