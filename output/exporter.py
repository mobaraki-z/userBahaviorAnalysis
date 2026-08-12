"""
User Behavior Analyzer
Export Module

Supports:

- JSON
- CSV
- Excel
"""


from pathlib import Path

import json

import pandas as pd


from core.config import Config

from core.logger import Logger

from core.exceptions import ExportException



class Exporter:
    """
    Exports analysis results.
    """


    def __init__(self):

        self.logger = Logger.get_logger()


        Config.initialize()



    def export(
        self,
        result
    ):


        self.logger.info(
            "Export started"
        )


        data = result.to_dict()


        try:


            if Config.EXPORT_JSON:

                self.export_json(
                    data
                )


            if Config.EXPORT_CSV:

                self.export_csv(
                    data
                )


            if Config.EXPORT_EXCEL:

                self.export_excel(
                    data
                )
            


        except Exception as error:


            raise ExportException(
                str(error)
            )


        self.logger.info(
            "Export completed"
        )

        self.export_tables(
            data
        )



    def export_json(
        self,
        data
    ):


        file_path = (

            Config.EXPORT_DIR /

            "analysis_result.json"

        )


        with open(

            file_path,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                data,

                file,

                indent=4,

                ensure_ascii=False,

                default=str

            )



    def export_csv(
        self,
        data
    ):


        rows = []


        for key, value in (

            data.get(
                "metrics",
                {}
            ).items()

        ):


            rows.append(

                {

                    "metric": key,

                    "value": value

                }

            )


        dataframe = pd.DataFrame(
            rows
        )


        dataframe.to_csv(

            Config.EXPORT_DIR /

            "analysis_metrics.csv",

            index=False,

            encoding="utf-8"

        )



    def export_excel(
        self,
        data
    ):


        rows = []


        for key, value in (

            data.get(
                "metrics",
                {}
            ).items()

        ):


            rows.append(

                {

                    "metric": key,

                    "value": value

                }

            )


        dataframe = pd.DataFrame(
            rows
        )


        dataframe.to_excel(

            Config.EXPORT_DIR /

            "analysis_metrics.xlsx",

            index=False,

            sheet_name=

            Config.EXCEL_SHEET_NAME

        )

    def export_tables(
        self,
        data
    ):

        tables = data.get(
            "tables",
            {}
        )

        for table_name, table_data in tables.items():

            if not isinstance(
                table_data,
                dict
            ):
                continue

            rows = []

            for key, value in table_data.items():

                if isinstance(
                    value,
                    dict
                ):

                    row = {
                        "id": key
                    }

                    row.update(value)

                else:

                    row = {
                        "id": key,
                        "value": value
                    }

                rows.append(row)

            dataframe = pd.DataFrame(
                rows
            )

            dataframe.to_csv(

                Config.EXPORT_DIR /

                f"{table_name}.csv",

                index=False,

                encoding="utf-8"

            )    

        