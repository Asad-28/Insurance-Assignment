import sys

def error_message_detail(error, error_detail: sys) -> str:
    """
    Extracts detailed error information including the file name, line number,
    and error message.

    :param error: Exception object containing the error
    :param error_detail: sys module to retrieve exception details
    :return: Formatted error message string with script name, line number, and error message
    """
    # Retrieve the exception traceback
    _, _, exc_tb = error_detail.exc_info()
    
    # Get the filename where the error occurred
    file_name = exc_tb.tb_frame.f_code.co_filename
    
    # Format the error message
    error_message = "Error occurred in python script name [{0}] line number [{1}] error message [{2}]".format(
        file_name, exc_tb.tb_lineno, str(error)
    )

    return error_message


class CustomException(Exception):
    """
    Custom exception class for handling Custom-related errors with detailed information.

    :param error_message: Error message in string format
    :param error_detail: sys module to retrieve exception details
    """
    def __init__(self, error_message: str, error_detail: sys) -> None:
        """
        Initializes CustomException with detailed error information.

        :param error_message: The error message to display
        :param error_detail: sys module to access traceback and exception details
        """
        super().__init__(error_message)

        # Format the detailed error message
        self.error_message = error_message_detail(
            error_message, error_detail=error_detail
        )

    def __str__(self) -> str:
        """
        Returns the detailed error message when the exception is printed.

        :return: Formatted detailed error message as a string
        """
        return self.error_message