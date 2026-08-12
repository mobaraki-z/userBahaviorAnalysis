"""
User Behavior Analyzer
Analysis Engine

Responsible for coordinating
different analysis components.
"""


from core.logger import Logger

from analyzer.behavior_analyzer import BehaviorAnalyzer

from models.result import AnalysisResult



class AnalysisEngine:
    """
    Controls analysis execution flow.
    """


    def __init__(self):

        self.logger = Logger.get_logger()

        self.behavior_analyzer = BehaviorAnalyzer()



    def analyze(
        self,
        dataset
    ):

        self.logger.info(
            "Analysis started"
        )


        result = AnalysisResult()


        profile = dataset.get_metadata(
            "profile"
        )


        if profile:

            result.set_profile(
                profile
            )


        behavior_result = (
            self.behavior_analyzer.analyze(
                dataset
            )
        )


        for key, value in (
            behavior_result.metrics.items()
        ):

            result.add_metric(
                key,
                value
            )


        for key, value in (
            behavior_result.tables.items()
        ):

            result.add_table(
                key,
                value
            )


        self.logger.info(
            "Analysis completed"
        )


        return result