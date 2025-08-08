from typing import Any
import sys
from src.constants.web_components_constants import PROMPT
from src.utils.logger import logging
from src.utils.exception import CustomException

def wrap_code(code: str) -> str:
    """
    Wraps a single-line expression in a print statement if needed.

    :param code: The code string to process.
    :return: Modified code string, possibly wrapped in print().
    """
    try:
        lines = code.strip().split("\n")
        if len(lines) == 1 and not lines[0].startswith(("for", "if", "def", "while", "df.", "print", "import")):
            return f"print({lines[0]})"
        return code
    except Exception as e:
        logging.error("Error wrapping code.")
        raise CustomException(e, __name__)

def ask_llm(query: str, model: Any) -> str:
    """
    Sends a query to the LLM and returns the generated code.

    :param query: The question or instruction to the LLM.
    :param model: The LLM instance with a generate_content method.
    :return: Cleaned and wrapped code string.
    :raises CustomException: If generation fails.
    """
    try:
        logging.info("Sending query to LLM.")
        response = model.generate_content(f"{PROMPT}{query}")
        code = response.text.strip()
        wrapped = wrap_code(code)
        logging.info("Code successfully received and wrapped from LLM.")
        return wrapped
    except Exception as e:
        logging.error("Failed to generate or wrap code from LLM.")
        raise CustomException(e, sys)

def execute_code(code: str, df: Any) -> None:
    """
    Executes the given Python code in a local scope with 'df' available.

    :param code: The code string to execute.
    :param df: The DataFrame to be available during execution.
    :raises CustomException: If execution fails.
    """
    local_vars = {"df": df}
    try:
        logging.info("Executing code with local DataFrame...")
        exec(code, {}, local_vars)
        logging.info("Code executed successfully.")
    except Exception as e:
        logging.error("Error during code execution.")
        raise CustomException(e, sys)