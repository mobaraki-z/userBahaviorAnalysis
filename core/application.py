"""
User Behavior Analyzer
Application Controller
"""

from pathlib import Path

from core.pipeline import Pipeline
from core.logger import Logger


class Application:
    """
    Main application controller.

    Responsible for:
    - Starting pipeline
    - Managing execution
    - Handling errors
    """


    def __init__(self):

        self.logger = Logger.get_logger()

        self.pipeline = Pipeline()



    def execute(
        self,
        file_path: Path
    ):

        try:

            self.logger.info(
                "Application started"
            )


            result = self.pipeline.run(
                file_path
            )


            self.logger.info(
                "Application finished successfully"
            )


            return result


        except Exception as error:


            self.logger.error(
                f"Application failed: {error}"
            )


            raise error