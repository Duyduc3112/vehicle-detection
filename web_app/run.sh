#!/bin/bash
# Deployment script for Vehicle Detection Web App

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/Scripts/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
