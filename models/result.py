"""
User Behavior Analyzer
Analysis Result Model
"""


class AnalysisResult:
    """
    Stores all analysis outputs.
    """


    def __init__(self):

        self.metrics = {}

        self.profile = None

        self.tables = {}

        self.metadata = {}



    def add_metric(
        self,
        name,
        value
    ):

        self.metrics[name] = value



    def add_table(
        self,
        name,
        value
    ):

        self.tables[name] = value



    def add_metadata(
        self,
        name,
        value
    ):

        self.metadata[name] = value



    def set_profile(
        self,
        profile
    ):

        self.profile = profile



    def get_metric(
        self,
        name
    ):

        return self.metrics.get(
            name
        )



    def to_dict(self):

        data = {

            "metrics":
                self.metrics,

            "tables":
                self.tables,

            "metadata":
                self.metadata

        }


        if self.profile:

            data["profile"] = (
                self.profile.to_dict()
            )


        return data