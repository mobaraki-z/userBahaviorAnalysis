"""
User Behavior Analyzer

Behavior analysis module.

Calculates:

- User statistics
- Event statistics
- Sessions
- Conversion
- Activity patterns
- KPI metrics
- Product analysis
- Market forecast
"""

from datetime import timedelta

import numpy as np
import pandas as pd

from core.config import Config
from core.logger import Logger
from models.result import AnalysisResult


class BehaviorAnalyzer:
    """
    Analyze user behavior patterns.
    """

    def __init__(self):

        self.logger = Logger.get_logger()

    def analyze(
        self,
        dataset
    ):

        self.logger.info(
            "Behavior analysis started"
        )

        dataframe = dataset.dataframe

        result = AnalysisResult()

        self.analyze_users(
            dataframe,
            result
        )

        self.analyze_events(
            dataframe,
            result
        )

        self.analyze_conversion(
            dataframe,
            result
        )

        self.analyze_sessions(
            dataframe,
            result
        )

        self.analyze_activity_time(
            dataframe,
            result
        )

        self.analyze_items(
            dataframe,
            result
        )

        self.forecast_market(
            dataframe,
            result
        )

        self.logger.info(
            "Behavior analysis completed"
        )

        return result

    def analyze_items(
        self,
        dataframe,
        result
    ):
        """
        Analyze product statistics.
        """

        if (
            "item_id" not in dataframe.columns
            or
            "event" not in dataframe.columns
        ):
            return

        views = (
            dataframe[
                dataframe["event"] == "view"
            ]
            .groupby("item_id")
            .size()
        )

        carts = (
            dataframe[
                dataframe["event"] == "addtocart"
            ]
            .groupby("item_id")
            .size()
        )

        sales = (
            dataframe[
                dataframe["event"] == "transaction"
            ]
            .groupby("item_id")
            .size()
        )

        item_summary = {}

        all_items = (
            set(views.index)
            .union(carts.index)
            .union(sales.index)
        )

        for item in all_items:

            view_count = int(
                views.get(item, 0)
            )

            cart_count = int(
                carts.get(item, 0)
            )

            sale_count = int(
                sales.get(item, 0)
            )

            conversion = 0

            if view_count > 0:

                conversion = round(
                    sale_count
                    / view_count
                    * 100,
                    2
                )

            item_summary[item] = {
                "views": view_count,
                "add_to_cart": cart_count,
                "sales": sale_count,
                "conversion_rate": conversion
            }

        top_sales = dict(
            sorted(
                item_summary.items(),
                key=lambda x: x[1]["sales"],
                reverse=True
            )[:10]
        )

        top_views = dict(
            sorted(
                item_summary.items(),
                key=lambda x: x[1]["views"],
                reverse=True
            )[:10]
        )

        result.add_table(
            "top_selling_items",
            top_sales
        )

        result.add_table(
            "top_viewed_items",
            top_views
        )
    def analyze_users(
        self,
        dataframe,
        result
    ):

        if "user_id" not in dataframe.columns:
            return

        total_users = (
            dataframe["user_id"]
            .nunique()
        )

        result.add_metric(
            "total_users",
            int(total_users)
        )

        avg_events = (
            len(dataframe)
            /
            total_users
        ) if total_users else 0

        result.add_metric(
            "average_events_per_user",
            round(avg_events, 2)
        )


    def analyze_events(
        self,
        dataframe,
        result
    ):

        total_events = len(dataframe)

        result.add_metric(
            "total_events",
            int(total_events)
        )

        if "event" not in dataframe.columns:
            return

        event_counts = (
            dataframe["event"]
            .value_counts()
        )

        event_distribution = {}

        for event, count in event_counts.items():

            percentage = (
                count
                /
                total_events
                *
                100
            ) if total_events else 0

            event_distribution[event] = {
                "count": int(count),
                "percentage": round(
                    percentage,
                    2
                )
            }

        result.add_table(
            "event_distribution",
            event_distribution
        )


    def analyze_conversion(
        self,
        dataframe,
        result
    ):

        if (
            "event" not in dataframe.columns
            or
            "user_id" not in dataframe.columns
        ):
            return

        total_users = (
            dataframe["user_id"]
            .nunique()
        )

        purchase_users = (
            dataframe[
                dataframe["event"]
                .astype(str)
                .str.lower()
                .isin(
                    Config.PURCHASE_EVENTS
                )
            ]["user_id"]
            .nunique()
        )

        conversion = (
            purchase_users
            /
            total_users
            *
            100
        ) if total_users else 0

        result.add_metric(
            "purchase_users",
            int(purchase_users)
        )

        result.add_metric(
            "conversion_rate",
            round(
                conversion,
                3
            )
        )

    def analyze_sessions(
        self,
        dataframe,
        result
    ):

        if (
            "user_id" not in dataframe.columns
            or
            "timestamp" not in dataframe.columns
        ):
            return

        sessions = 0
        durations = []

        ordered = dataframe.sort_values(
            [
                "user_id",
                "timestamp"
            ]
        )

        for user_id, group in ordered.groupby(
            "user_id"
        ):

            previous = None
            session_start = None

            for timestamp in group["timestamp"]:

                if previous is None:

                    sessions += 1
                    session_start = timestamp

                else:

                    difference = (
                        timestamp -
                        previous
                    )

                    if (
                        difference >
                        timedelta(
                            minutes=Config.SESSION_TIMEOUT_MINUTES
                        )
                    ):

                        sessions += 1

                        if session_start is not None:

                            durations.append(
                                (
                                    previous -
                                    session_start
                                ).total_seconds()
                            )

                        session_start = timestamp

                previous = timestamp

        result.add_metric(
            "total_sessions",
            sessions
        )

        if durations:

            result.add_metric(
                "average_session_duration_seconds",
                round(
                    sum(durations)
                    /
                    len(durations),
                    2
                )
            )


    def analyze_activity_time(
        self,
        dataframe,
        result
    ):

        if "timestamp" not in dataframe.columns:
            return

        hours = (
            dataframe["timestamp"]
            .dt.hour
            .value_counts()
            .sort_index()
            .to_dict()
        )

        result.add_table(
            "active_hours",
            hours
        )

    def forecast_market(
        self,
        dataframe,
        result
    ):
        """
        Short-term market forecast using
        60-day history + EMA + Linear Trend.
        """

        required_columns = {
            "timestamp",
            "item_id",
            "event"
        }

        if not required_columns.issubset(
            dataframe.columns
        ):
            return

        sales = dataframe[
            dataframe["event"] == "transaction"
        ].copy()

        if sales.empty:
            return

        last_date = (
            sales["timestamp"]
            .max()
            .normalize()
        )

        first_date = (
            last_date -
            pd.Timedelta(days=59)
        )

        sales = sales[
            sales["timestamp"] >= first_date
        ]

        forecast_table = {}

        grouped = sales.groupby("item_id")

        for item_id, group in grouped:

            daily_sales = (
                group
                .set_index("timestamp")
                .resample("D")
                .size()
            )

            if len(daily_sales) < 7:
                continue

            daily_sales = daily_sales.reindex(
                pd.date_range(
                    first_date,
                    last_date,
                    freq="D"
                ),
                fill_value=0
            )

            ema = (
                daily_sales
                .ewm(
                    span=7,
                    adjust=False
                )
                .mean()
            )

            x = np.arange(
                len(ema)
            )

            slope, intercept = np.polyfit(
                x,
                ema.values,
                1
            )

            future = []

            for day in range(1, 4):

                value = (
                    intercept +
                    slope *
                    (len(ema) + day)
                )

                value = max(
                    value,
                    0
                )

                future.append(
                    round(
                        float(value),
                        2
                    )
                )

            forecast_table[int(item_id)] = {
                "last_ema": round(
                    float(
                        ema.iloc[-1]
                    ),
                    2
                ),
                "trend": round(
                    float(slope),
                    4
                ),
                "forecast_day_1": future[0],
                "forecast_day_2": future[1],
                "forecast_day_3": future[2]
            }

        forecast_table = dict(

            sorted(

                forecast_table.items(),

                key=lambda x:
                    x[1]["forecast_day_3"],

                reverse=True

            )[:10]

        )

        confidence = {}

        for item, values in forecast_table.items():

            scores = [
                values["forecast_day_1"],
                values["forecast_day_2"],
                values["forecast_day_3"]
            ]

            mean = np.mean(scores)

            std = np.std(scores)

            if mean == 0:

                confidence_score = 0

            else:

                coefficient = std / mean

                confidence_score = max(0,min(100,round((1 - coefficient) * 100,2)))

            confidence[item] = {

                "confidence": confidence_score

            }

        result.add_table(
            "forecast_confidence",
            confidence
        )
        result.add_table(
            "market_forecast",
            forecast_table
        )

        

        declining_products = {}

        for item, values in forecast_table.items():

            decline = (
                values["forecast_day_1"]
                -
                values["forecast_day_3"]
            )

            if decline > 0:

                declining_products[item] = {

                    "decline": round(
                        decline,
                        2
                    ),

                    "forecast_day_3":
                        values["forecast_day_3"]

                }

        declining_products = dict(

            sorted(

                declining_products.items(),

                key=lambda x:
                    x[1]["decline"],

                reverse=True

            )[:10]

        )

        result.add_table(

            "declining_products",

            declining_products

        )
        summary = {

            "predicted_top_product":
                next(iter(forecast_table))
                if forecast_table else None,

            "predicted_products":
                len(forecast_table),

            "declining_products":
                len(declining_products),

            "average_forecast_day3":
                round(
                    np.mean(
                        [
                            x["forecast_day_3"]
                            for x in forecast_table.values()
                        ]
                    ),
                    2
                )
                if forecast_table else 0

        }

        result.add_table(

            "forecast_summary",

            summary

        )
        forecast_score = {}

        for item in forecast_table:

            forecast = forecast_table[item]

            confidence_value = confidence.get(
                item,
                {}
            ).get(
                "confidence",
                0
            )

            score = round(

                forecast["forecast_day_3"] *(confidence_value/100),2

            )

            forecast_score[item] = {

                "score": round(
                    score,
                    2
                ),

                "forecast_day_3":
                    forecast["forecast_day_3"],

                "confidence":
                    confidence_value

            }

        forecast_score = dict(

            sorted(

                forecast_score.items(),

                key=lambda x:
                    x[1]["score"],

                reverse=True

            )[:10]

        )

        result.add_table(

            "forecast_score",

            forecast_score

        )