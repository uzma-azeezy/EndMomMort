# EndMomMort

## Introduction

**EndMomMort** is a machine learning-based web application developed to assist in maternal and fetal healthcare through predictive analytics. The system predicts pregnancy risk levels using maternal health parameters and evaluates fetal health using Cardiotocography (CTG) data. It aims to support early risk identification and assist healthcare professionals in making informed clinical decisions.

---

## Features

### Pregnancy Risk Prediction

* Predicts pregnancy risk as **Low**, **Medium**, or **High**.
* Uses maternal health parameters including:

  * Age
  * Diastolic Blood Pressure
  * Blood Glucose Level
  * Body Temperature
  * Heart Rate
* Helps identify high-risk pregnancies for timely medical intervention.

### Fetal Health Prediction

* Predicts fetal health using Cardiotocography (CTG) measurements.
* Classifies fetal condition into:

  * Normal
  * Suspect
  * Pathological
* Supports early diagnosis and clinical decision-making.

### Dashboard

* Displays interactive visualizations of maternal healthcare data.
* Provides insights using bubble charts and pie charts.
* Helps users understand maternal healthcare trends and statistics.

---

## Technologies Used

* Python
* Streamlit
* Scikit-learn
* NumPy
* Pandas
* Plotly
* Pickle

---

## Project Structure

```text
EndMomMort/
│
├── codebase/
│   ├── __pycache__/
│   └── dashboard_graphs.py
│
├── graphics/
│   ├── about us.png
│   ├── pregnancy_risk_image.jpg
│   ├── fetal_health_image.jpg
│   └── dashboard.png
│
├── model/
│   ├── finalized_maternal_model.sav
│   ├── fetal_health_classifier.sav
│   └── scaler_maternal_model.sav
│
├── notebook/
│   ├── fetal_health_classifier.ipynb
│   └── maternal_predicting_pregnancy_risk.ipynb
│
├── main.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

## Installation

Install all required dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Streamlit application using:

```bash
streamlit run main.py
```

After running the command, the application will open in your default web browser.

---


## Future Enhancements

* Integration with hospital databases.
* Real-time patient monitoring.
* Additional maternal health prediction models.
* Improved dashboard analytics.
* Cloud deployment for remote accessibility.

---



