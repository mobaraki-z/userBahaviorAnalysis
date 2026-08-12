"""
User Behavior Analyzer
Main Processing Pipeline
"""

from pathlib import Path

from core.logger import Logger

from loader.loader_factory import LoaderFactory

from models.dataset import Dataset

from analyzer.data_processor import DataProcessor
from analyzer.analysis_engine import AnalysisEngine

from output.reporter import Reporter
from output.exporter import Exporter



class Pipeline:
    """
    Main data processing pipeline.

    Flow:

    Input File
        |
        v
    Loader
        |
        v
    Dataset
        |
        v
    Data Processor
        |
        v
    Analysis Engine
        |
        v
    Report + Export
    """


    def __init__(self):

        self.logger = Logger.get_logger()

        self.loader_factory = LoaderFactory()

        self.processor = DataProcessor()

        self.analysis_engine = AnalysisEngine()

        self.reporter = Reporter()

        self.exporter = Exporter()



    def run(
        self,
        file_path: Path
    ):

        self.logger.info(
            "Pipeline execution started"
        )


        dataset = self.load_dataset(
            file_path
        )


        processed_dataset = (
            self.processor.process(
                dataset
            )
        )


        result = (
            self.analysis_engine.analyze(
                processed_dataset
            )
        )


        self.reporter.generate(
            result
        )


        self.exporter.export(
            result
        )


        self.logger.info(
            "Pipeline completed"
        )


        return result



    def load_dataset(
        self,
        file_path
    ):

        self.logger.info(
            f"Loading dataset: {file_path}"
        )


        loader = (
            self.loader_factory.create(
                file_path
            )
        )


        dataframe = (
            loader.load(
                file_path
            )
        )


        return Dataset(
            dataframe=dataframe,
            source=file_path
        )