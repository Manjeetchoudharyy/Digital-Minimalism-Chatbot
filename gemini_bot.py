import os
import streamlit as st
import random
import google.generativeai as genai
from prompts.prompt_templates import get_prompt_template

# Set your Gemini API key directly here
GEMINI_API_KEY = "AIzaSyDqkH59sAyf900f9aHbFoe6giRM_BUkQX8"  # ← REPLACE THIS WITH YOUR ACTUAL GEMINI API KEY

# Configure the Gemini API
genai.configure(api_key=GEMINI_API_KEY)

def get_ai_response(user_input, user_data):
    """
    Get AI response using Google's Gemini API
    
    Args:
        user_input (str): The user's message
        user_data (dict): The user's data including history, screen time, etc.
    
    Returns:
        str: The AI's response
    """
    try:
        # Format the prompt with user data
        behavior_class = user_data.get("behavior_class", 0)
        screen_time = user_data.get("screen_time", [4.0])[-1] if user_data.get("screen_time") else 4.0
        apps = user_data.get("apps", ["Unknown"])[-1] if user_data.get("apps") else "Unknown"
        goals = user_data.get("goals", "Reduce screen time")
        
        # Create a simple prompt
        prompt = f"""
You are a Digital Minimalism Coach helping someone improve their relationship with technology.

User Info:
- Behavior class: {behavior_class} (1=Minimal, 2=Light, 3=Moderate, 4=Heavy, 5=Excessive)
- Current screen time: {screen_time} hours per day
- Most used apps: {apps}
- Personal goal: {goals}

Please respond to this question: {user_input}
"""
        
        # Try with the simplest approach
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)
        
        return response.text
                
    except Exception as e:
        return f"Error connecting to Gemini: {str(e)}"