"""
Application Exception Definitions
"""


class ApplicationException(Exception):
    """
    Base application exception.
    """



class ConfigurationException(
    ApplicationException
):
    pass



class FileLoadException(
    ApplicationException
):
    pass



class UnsupportedFormatException(
    ApplicationException
):
    pass



class ValidationException(
    ApplicationException
):
    pass



class CleaningException(
    ApplicationException
):
    pass



class AnalysisException(
    ApplicationException
):
    pass



class ExportException(
    ApplicationException
):
    pass



class ReportException(
    ApplicationException
):
    pass