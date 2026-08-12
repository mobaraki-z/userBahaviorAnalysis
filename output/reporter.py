"""
User Behavior Analyzer
Console Reporting Module
"""


from core.logger import Logger



class Reporter:
    """
    Generates readable console reports.
    """


    def __init__(self):

        self.logger = Logger.get_logger()



    def generate(
        self,
        result
    ):

        self.logger.info(
            "Generating console report"
        )


        data = result.to_dict()


        print("\n")
        print("=" * 60)
        print(" USER BEHAVIOR ANALYSIS REPORT ")
        print("=" * 60)


        self.print_metrics(
            data.get(
                "metrics",
                {}
            )
        )


        self.print_tables(
            data.get(
                "tables",
                {}
            )
        )


        self.print_profile(
            data.get(
                "profile"
            )
        )


        print("=" * 60)
        print(" END OF REPORT ")
        print("=" * 60)



    def print_metrics(
        self,
        metrics
    ):

        print("\n[KPI METRICS]")
        print("-" * 40)


        if not metrics:

            print("No metrics available")

            return


        for key, value in metrics.items():

            print(
                f"{key}: {value}"
            )



    def print_tables(
        self,
        tables
    ):

        print("\n[ANALYSIS TABLES]")
        print("-" * 40)


        if not tables:

            print("No analysis tables")

            return


        for name, table in tables.items():

            print(
                f"\n{name}:"
            )


            if isinstance(
                table,
                dict
            ):

                for key, value in table.items():

                    print(
                        f"  {key}: {value}"
                    )

            else:

                print(table)



    def print_profile(
        self,
        profile
    ):

        if not profile:

            return


        print("\n[DATASET PROFILE]")
        print("-" * 40)


        # profile is already dictionary
        if isinstance(
            profile,
            dict
        ):

            for key, value in profile.items():

                if key != "columns":

                    print(
                        f"{key}: {value}"
                    )


            if "columns" in profile:

                print(
                    f"columns_count: {len(profile['columns'])}"
                )


            return


        # fallback if object is passed
        if hasattr(
            profile,
            "to_dict"
        ):

            profile_data = profile.to_dict()


            for key, value in profile_data.items():

                print(
                    f"{key}: {value}"
                )