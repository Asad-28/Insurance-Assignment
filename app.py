from flask import Flask, render_template, request, send_from_directory, jsonify
import pandas as pd
import numpy as np
import os
import pandas as pd
import google.generativeai as genai
import io
from dotenv import load_dotenv
from src.pipeline.prediction import make_prediction
from src.web.components.overview import generate_column_insights, generate_dataset_stats
from src.web.components.query import ask_llm, execute_code
from src.utils.exception import CustomException
from src.utils.logger import logging
from src.constants.components_constants import DATA_FILE_PATH
from src.constants.web_components_constants import PROMPT, LLM
from src.utils.csv_handler import read_data
from src.configuration.app_config import flask_app_config




template_dir = os.path.abspath("src/web/html")
app = Flask(__name__, template_folder=template_dir)


# Load environment and configure model
load_dotenv(override=True)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

try:
    df = read_data(DATA_FILE_PATH)
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel(LLM)
except Exception as e:
    logging.error("Error initializing data or model.")
    raise CustomException(e, __name__)



@app.route("/")
def index():
    """
    Displays the dataset overview page with stats and insights.

    :return: Rendered HTML template with dataset stats and column insights.
    """
    try:
        stats = generate_dataset_stats(df)
        insights = generate_column_insights(df)
        paginated = [insights[i:i + 10] for i in range(0, len(insights), 10)]
        return render_template("overview.html", stats=stats, pages=paginated)
    except Exception as e:
        logging.error("Error loading overview: %s", e)
        raise CustomException(e, __name__)

@app.route("/predict", methods=["GET", "POST"])
def predict():
    """
    Handles form submission for making predictions.

    :return: Rendered prediction page with prediction results or error.
    """
    context = {}
    try:
        if request.method == "POST":
            features = [
                int(request.form["Age"]),
                int(request.form["AnyTransplants"]),
                int(request.form["AnyChronicDiseases"]),
                int(request.form["Weight"]),
                int(request.form["HistoryOfCancerInFamily"]),
                int(request.form["NumberOfMajorSurgeries"]),
            ]
            result = make_prediction(features)
            context["prediction"] = round(result, 2)
    except Exception as e:
        logging.error("Prediction failed: %s", e)
        context["error"] = f"Prediction failed: {str(e)}"
    return render_template("prediction.html", context=context)




@app.route("/query-page", methods=["GET"])
def query_page():
    """
    Serves the chat query page.

    :return: Rendered chat HTML page.
    """
    return render_template("chat.html")


@app.route("/chat", methods=["POST"])
def chat():
    """
    Handles chat queries by sending them to the LLM and executing generated code.

    :return: JSON with generated code and execution output.
    """
    try:
        question = request.json.get("question", "")
        if not question:
            return jsonify({"error": "No question provided"}), 400

        code = ask_llm(question, model)

        f = io.StringIO()
        try:
            execute_code(code, df)
            output = "Code executed successfully."
        except Exception as e:
            output = f"Error during code execution: {str(e)}"

        return jsonify({"code": code, "output": output})
    except Exception as e:
        logging.error("Chat error: %s", e)
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=flask_app_config['debug'],  port=flask_app_config['port'])
