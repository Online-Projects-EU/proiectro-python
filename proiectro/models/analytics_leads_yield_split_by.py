from enum import Enum


class AnalyticsLeadsYieldSplitBy(str, Enum):
    FIRST_LIST = "first_list"
    LIST = "list"
    SOURCE = "source"

    def __str__(self) -> str:
        return str(self.value)
