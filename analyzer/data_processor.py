"""
User Behavior Analyzer
Data Processing Engine

Responsibilities:

- Column inspection
- Column mapping
- Validation
- Cleaning
- Profiling
- Type conversion
"""


import pandas as pd

from models.profile import (
    DatasetProfile,
    ColumnProfile
)

from core.config import Config

from core.logger import Logger

from core.exceptions import (
    ValidationException,
    CleaningException
)



class DataProcessor:
    """
    Main data preparation component.
    """


    def __init__(self):

        self.logger = Logger.get_logger()



    def process(
        self,
        dataset
    ):

        self.logger.info(
            "Data processing started"
        )


        self.inspect(
            dataset
        )


        self.normalize_columns(
            dataset
        )


        self.validate(
            dataset
        )


        self.clean(
            dataset
        )


        self.convert_types(
            dataset
        )


        profile = self.create_profile(
            dataset
        )


        dataset.add_metadata(
            "profile",
            profile
        )


        self.logger.info(
            "Data processing completed"
        )


        return dataset





    def inspect(
        self,
        dataset
    ):


        dataframe = dataset.dataframe


        dataset.add_metadata(

            "original_columns",

            list(
                dataframe.columns
            )

        )


        dataset.add_metadata(

            "original_rows",

            len(dataframe)

        )





    def normalize_columns(
        self,
        dataset
    ):


        dataframe = dataset.dataframe


        mapping = {}



        for column in dataframe.columns:


            clean_name = str(column).strip().lower()



            normalized = Config.normalize_column(

                clean_name

            )


            mapping[column] = normalized



        dataframe.rename(

            columns=mapping,

            inplace=True

        )



        dataset.add_metadata(

            "column_mapping",

            mapping

        )





    def validate(
        self,
        dataset
    ):


        dataframe = dataset.dataframe



        if dataframe.empty:

            raise ValidationException(

                "Dataset is empty"

            )



        if len(dataframe.columns) == 0:

            raise ValidationException(

                "No columns found"

            )



    def clean(
        self,
        dataset
    ):


        try:


            dataframe = dataset.dataframe



            before = len(

                dataframe

            )



            dataframe.drop_duplicates(

                inplace=True

            )



            dataframe.dropna(

                how="all",

                inplace=True

            )



            text_columns = dataframe.select_dtypes(

                include="object"

            ).columns



            for column in text_columns:


                dataframe[column] = (

                    dataframe[column]

                    .astype(str)

                    .str.strip()

                )



            if "event" in dataframe.columns:


                dataframe["event"] = (

                    dataframe["event"]

                    .str.lower()

                )



            after = len(

                dataframe

            )



            dataset.add_metadata(

                "removed_rows",

                before - after

            )



        except Exception as error:


            raise CleaningException(

                str(error)

            )





    def convert_types(
        self,
        dataset
    ):


        dataframe = dataset.dataframe



        if "timestamp" in dataframe.columns:



            if not pd.api.types.is_datetime64_any_dtype(

                dataframe["timestamp"]

            ):


                dataframe["timestamp"] = pd.to_datetime(

                    dataframe["timestamp"],

                    unit="ms",

                    errors="coerce"

                )





    def create_profile(
        self,
        dataset
    ):


        dataframe = dataset.dataframe


        profile = DatasetProfile()



        profile.total_rows = len(

            dataframe

        )


        profile.total_columns = len(

            dataframe.columns

        )



        profile.duplicate_rows = int(

            dataframe.duplicated()

            .sum()

        )



        profile.missing_values = int(

            dataframe.isna()

            .sum()

            .sum()

        )



        total_cells = (

            profile.total_rows *

            profile.total_columns

        )



        if total_cells:


            profile.missing_percentage = round(

                (

                    profile.missing_values /

                    total_cells

                )

                *

                100,

                2

            )



        profile.memory_usage_mb = round(

            dataframe.memory_usage(

                deep=True

            )

            .sum()

            /

            (1024 * 1024),

            2

        )



        for column in dataframe.columns:


            info = ColumnProfile(

                name=column,

                data_type=str(

                    dataframe[column]

                    .dtype

                ),

                missing_values=int(

                    dataframe[column]

                    .isna()

                    .sum()

                ),

                unique_values=int(

                    dataframe[column]

                    .nunique()

                )

            )



            profile.add_column(

                info

            )



        profile.calculate_quality_score()



        return profile