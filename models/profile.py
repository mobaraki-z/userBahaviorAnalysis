"""
User Behavior Analyzer
Dataset Profiling Models
"""


class ColumnProfile:
    """
    Stores information about a single column.
    """


    def __init__(
        self,
        name,
        data_type,
        missing_values,
        unique_values
    ):

        self.name = name

        self.data_type = data_type

        self.missing_values = missing_values

        self.unique_values = unique_values



    def to_dict(self):

        return {

            "name": self.name,

            "data_type": self.data_type,

            "missing_values": self.missing_values,

            "unique_values": self.unique_values

        }





class DatasetProfile:
    """
    Stores complete dataset profile.
    """


    def __init__(self):

        self.total_rows = 0

        self.total_columns = 0

        self.columns = []

        self.quality_score = 0


        self.duplicate_rows = 0

        self.missing_values = 0

        self.missing_percentage = 0

        self.memory_usage_mb = 0



    def add_column(
        self,
        column_profile
    ):

        self.columns.append(
            column_profile
        )



    def calculate_quality_score(self):

        if self.total_rows == 0:

            self.quality_score = 0

            return



        missing = sum(

            column.missing_values

            for column

            in self.columns

        )


        total_cells = (

            self.total_rows *

            self.total_columns

        )



        if total_cells == 0:

            self.quality_score = 0

            return



        self.quality_score = round(

            (

                1 -

                (

                    missing /

                    total_cells

                )

            )

            *

            100,

            2

        )



    def to_dict(self):

        return {

            "total_rows":

                self.total_rows,


            "total_columns":

                self.total_columns,


            "quality_score":

                self.quality_score,


            "duplicate_rows":

                self.duplicate_rows,


            "missing_values":

                self.missing_values,


            "missing_percentage":

                self.missing_percentage,


            "memory_usage_mb":

                self.memory_usage_mb,


            "columns":

                [

                    column.to_dict()

                    for column

                    in self.columns

                ]

        }