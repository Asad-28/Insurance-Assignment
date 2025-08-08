<div align="center">
  <img src="assests/logo.png" alt="Project Logo" width="200"/>
</div>
<div align="center">
<h1>Insurance AI Tools</h1>
<p>

<br/>
<img src="https://img.shields.io/badge/Python-3.12-blue" alt="Python Badge">
<img src="https://img.shields.io/badge/Model-GradientBoostingClassifier-orange" alt="Model Badge">
<img src="https://img.shields.io/badge/Analysis-Excel-green" alt="Analysis Badge">
<img src="https://img.shields.io/badge/License-MIT-yellow" alt="License Badge">
</p>
</div>

This project is an end-to-end machine learning pipeline that predicts **medical insurance premiums** based on personal and demographic features. It includes data preprocessing, model training, evaluation, and a minimal web interface for interaction.

---

## 🚀 Features

- 🔍 EDA and preprocesses medical data.
- 📊 Trains a Gradient Boosting Classifier.
- 📈 Evaluation metrics.
- 🧩 Modular design using `components`, `configuration`, `entity`, and `pipeline` layers.
- 🕸️ Web UI with interactive HTML templates for prediction and EDA visualization.
- 🧪 Includes notebooks for experimentation and model selection.

---

## 📁 Project Structure

```bash
.
├── app.py                     # Entry-point web app
├── artifacts/                # Trained model saved here
├── data/                     # Raw input data
├── docs/                     # EDA reports, analysis
├── notebooks/                # Jupyter notebooks for exploration
├── src/                      # Source code package
│   ├── components/           # Data processor & model trainer
│   ├── configuration/        # All configuration classes
│   ├── constants/            # Constants used across the app
│   ├── entity/               # Artifact and config entity classes
│   ├── model/                # Custom model logic and metrics
│   ├── pipeline/             # Training and prediction orchestration
│   ├── utils/                # Utility modules (loggers, handlers, etc.)
│   └── web/                  # Web components and HTML templates
├── README.md
├── requirements.txt
└── setup.py
```

## ▶️ Running Locally

#### 🔧 Installation
```bash
git clone https://github.com/yourusername/auto-corrector.git
pip install -e .
```

#### ▶️ Usage
```bash
python app.py
```
Here’s a polished note you can add to your README.md under the 🧠 AI Chat Module or 🔐 Setup section:


### 🔐 Note for Chat Functionality

To enable AI chat features powered by Google Gemini, add your Gemini API key to a .env file in the project root:

```bash
GEMINI_API_KEY=your_api_key_here
```
💡 Don’t share your API key publicly. Consider adding .env to your .gitignore.

## 📃 License

This project is licensed under the MIT License. See the LICENSE file for more information.

⸻

## 🤝 Contributing

Contributions, issues, and suggestions are welcome!
Fork it, star it, and let’s build it together 🚀

## 🙏 Acknowledgements

	•	Data Source: 
	•	Built with ❤️ using Python, Scikit-learn, Flask, and Jupyter

---

Let me know if you want a `Dockerfile`, deployment section, or badge links customized to your GitHub repo.