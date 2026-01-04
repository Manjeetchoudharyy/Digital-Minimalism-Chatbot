import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime
import plotly.express as px
from streamlit_tags import st_tags

# Import custom modules
from onboarding import show_onboarding
from gemini_bot import get_ai_response
from data_analysis import analyze_user_data, get_behavior_class
from challenges import get_daily_challenge, get_tip
from utils import load_user_data, save_user_data, ensure_data_directory

# Page configuration
st.set_page_config(
    page_title="Digital Minimalism Coach",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "user_onboarded" not in st.session_state:
    st.session_state.user_onboarded = False
if "user_data" not in st.session_state:
    st.session_state.user_data = {
        "screen_time": [],
        "apps": [],
        "feelings": [],
        "goals": "",
        "challenges_completed": 0,
        "behavior_class": 0,
        "chat_history": []
    }
if "current_challenge" not in st.session_state:
    st.session_state.current_challenge = None

# Try to load existing user data
user_data = load_user_data()
if user_data:
    st.session_state.user_data = user_data
    st.session_state.user_onboarded = True

# Ensure data directory exists
ensure_data_directory()

# Move dataset file if it exists in the root directory
if os.path.exists("user_behavior_dataset.csv") and not os.path.exists("data/user_behavior_dataset.csv"):
    import shutil
    os.makedirs("data", exist_ok=True)
    shutil.copy("user_behavior_dataset.csv", "data/user_behavior_dataset.csv")

# Sidebar
with st.sidebar:
    st.title("📱 Digital Minimalism Coach")
    st.markdown("Your AI companion for healthier digital habits.")
    
    if st.session_state.user_onboarded:
        st.subheader("Your Digital Profile")
        if st.session_state.user_data["screen_time"]:
            st.metric("Latest Screen Time", f"{st.session_state.user_data['screen_time'][-1]} hours")
        
        st.subheader("Most Used Apps")
        if st.session_state.user_data["apps"]:
            for app in st.session_state.user_data["apps"][-1].split(","):
                st.markdown(f"- {app.strip()}")
        
        # Show challenges completed
        st.metric("Challenges Completed", st.session_state.user_data["challenges_completed"])
        
        # Reset button
        if st.button("Reset My Data"):
            st.session_state.user_onboarded = False
            st.session_state.user_data = {
                "screen_time": [],
                "apps": [],
                "feelings": [],
                "challenges_completed": 0,
                "behavior_class": 0,
                "chat_history": []
            }
            save_user_data(st.session_state.user_data)
            st.rerun()

    # Add this to the sidebar section
    if "openai_api_key" in st.session_state and st.session_state.openai_api_key:
        if st.sidebar.button("Clear API Key"):
            st.session_state.openai_api_key = None
            st.sidebar.success("API key cleared. You'll need to enter it again to chat.")
            st.rerun()

# Main app
if not st.session_state.user_onboarded:
    # Show onboarding
    show_onboarding()
else:
    tab1, tab2, tab3, tab4 = st.tabs(["💬 Chat With Coach", "📈 Track Progress", "🔍 Insights", "📆 Challenges"])
    
    with tab1:
        # --- HEADER ---
        # st.header(" 💬 Chat with Your Digital Minimalism Coach")

        # --- CHAT STYLING ---
        st.markdown("""
            <style>
            .chat-container {
                display: flex;
                flex-direction: column;
                padding: 1rem;
            }

            .chat-message {
                # display: inline-block;
                padding: 1rem 1.5rem;
                margin: 0.5rem 0;
                border-radius: 16px;
                max-width: 75%;
                font-family: 'Segoe UI', sans-serif;
                font-size: 1rem;
                line-height: 1.5;
                box-shadow: 0 2px 6px rgba(0,0,0,0.08);
                word-wrap: break-word;
                transition: all 0.3s ease;
                width: fit-content;
            }
                    
            # .chat-message {
                
            #     # padding: 1rem 1.5rem;
            #     border-radius: 20px;
            #     line-height: 1.5;
            #     font-size: 1rem;
            #     word-wrap: break-word;
            #     max-width: 75%;
                
            #     position: relative;
            #     box-shadow: 0 2px 5px rgba(0,0,0,0.05);
            # }

            /* Light mode styles */
            @media (prefers-color-scheme: light) {
                .user-message {
                    margin-left: auto;
                    background: linear-gradient(135deg, #000, #000);
                    align-self: flex-end;
                    text-align: right;
                    color: #333;
                }

                .coach-message {
                    margin-right: auto;
                    background: linear-gradient(135deg, #F1F0F0, #E3E3E3);
                    align-self: flex-start;
                    text-align: left;
                    color: #222;
                }
            }

            /* Dark mode styles */
            @media (prefers-color-scheme: dark) {
                .user-message {
                    margin-left: auto;
                    background: linear-gradient(135deg, #2B6BA5, #1F4E78);
                    align-self: right;
                    text-align: right;
                    color: #ffffff;
                }

                .coach-message {
                    margin-right: auto;
                    background: linear-gradient(135deg, #424242, #616161);
                    align-self: left;
                    text-align: left;
                    color: #ffffff;
                }

                .chat-message {
                    box-shadow: 0 2px 6px rgba(255, 255, 255, 0.05);
                }
            }

            .chat-message:hover {
                transform: scale(1.02);
            }
            </style>
        """, unsafe_allow_html=True)


        # --- CHAT DISPLAY ---
        st.header("💬 Ask your coach anything about digital habits:")
        chat_container = st.container()

        if "user_input" not in st.session_state:
            st.session_state.user_input = ""

        with chat_container:
            st.markdown('<div class="chat-container">', unsafe_allow_html=True)
            for message in st.session_state.user_data["chat_history"]:
                role = message["role"]
                content = message["content"]
                if role == "user":
                    st.markdown(f'<div class="chat-message user-message"><b>You:</b><br>{content}</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="chat-message coach-message"><b>Coach:</b><br>{content}</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        # --- MESSAGE HANDLING ---
        def submit_message():
            if st.session_state.user_input.strip():
                user_message = st.session_state.user_input.strip()

                # Save user message
                st.session_state.user_data["chat_history"].append({"role": "user", "content": user_message})

                # Get AI response
                response = get_ai_response(user_message, st.session_state.user_data)

                # Save AI message
                st.session_state.user_data["chat_history"].append({"role": "assistant", "content": response})

                save_user_data(st.session_state.user_data)

                # Clear input
                st.session_state.user_input = ""

        # --- USER INPUT ---
        st.text_input(
            "💬 Type your message here and press Enter:",
            key="user_input",
            on_change=submit_message,
            placeholder="e.g., How can I reduce screen time before bed?"
        )

    with tab2:

        st.header("📊 Track Your Progress")
        
        # Form for daily tracking
        with st.form("daily_tracking"):
            st.subheader("Update Today's Usage")
            
            new_screen_time = st.number_input("Today's screen time (hours)", min_value=0.0, max_value=24.0, step=0.5)

            new_apps = st.text_input("Most used apps today (comma-separated)")

            new_feeling = st.select_slider(
                "How do you feel about your screen time today?",
                options=["Very Unhappy", "Unhappy", "Neutral", "Happy", "Very Happy"]
            )
            
            submitted = st.form_submit_button("Save Today's Data")
            if submitted:
                # Add new data
                st.session_state.user_data["screen_time"].append(new_screen_time)
                st.session_state.user_data["apps"].append(new_apps)
                st.session_state.user_data["feelings"].append(new_feeling)
                
                # Update behavior class based on screen time
                st.session_state.user_data["behavior_class"] = get_behavior_class(new_screen_time)
                
                # Save user data
                save_user_data(st.session_state.user_data)
                
                st.success("Data saved successfully!")
                st.rerun()
        
        # Display progress charts if we have data
        if len(st.session_state.user_data["screen_time"]) > 0:
            st.subheader("Your Screen Time Trend")
            
            # Create dataframe for charting
            chart_data = pd.DataFrame({
                "Date": [f"Day {i+1}" for i in range(len(st.session_state.user_data["screen_time"]))],
                "Screen Time (hours)": st.session_state.user_data["screen_time"],
                "Feeling": st.session_state.user_data["feelings"] if len(st.session_state.user_data["feelings"]) == len(st.session_state.user_data["screen_time"]) else ["Neutral"] * len(st.session_state.user_data["screen_time"])
            })
            
            # Plot the trend
            fig = px.line(
                chart_data, 
                x="Date", 
                y="Screen Time (hours)",
                markers=True,
                color_discrete_sequence=["#FF4B4B"]
            )
            st.plotly_chart(fig, use_container_width=True)
            
            # App usage analysis
            if st.session_state.user_data["apps"]:
                st.subheader("Most Used Apps")
                
                # Get all apps mentioned
                all_apps = []
                for app_list in st.session_state.user_data["apps"]:
                    all_apps.extend([app.strip() for app in app_list.split(",")])
                
                # Count occurrences
                app_counts = pd.Series(all_apps).value_counts().reset_index()
                app_counts.columns = ["App", "Count"]
                
                # Plot bar chart of app usage
                fig = px.bar(
                    app_counts, 
                    x="App", 
                    y="Count",
                    title="Frequency of App Usage",
                    color_discrete_sequence=["#4B4BFF"]
                )
                st.plotly_chart(fig, use_container_width=True)

    with tab3:
        st.header("🔍 Digital Usage Insights")
        
        # Load the user behavior dataset
        try:
            behavior_df = pd.read_csv("data/user_behavior_dataset.csv")
            
            st.subheader("User Behavior Classes")
            st.markdown("""
            Our system classifies digital behavior into 5 categories:
            
            1. **Minimal User** - Less than 2 hours screen time
            2. **Light User** - 2-4 hours screen time
            3. **Moderate User** - 4-6 hours screen time
            4. **Heavy User** - 6-8 hours screen time
            5. **Excessive User** - More than 8 hours screen time
            """)
            
            # Show distribution of behavior classes
            # fig = px.histogram(
            #     behavior_df, 
            #     x="User Behavior Class",
            #     title="Distribution of User Behavior Classes in Dataset",
            #     color_discrete_sequence=["#00CC96"]
            # )
            # st.plotly_chart(fig, use_container_width=True)

            class_counts = behavior_df['User Behavior Class'].value_counts().sort_index().reset_index()
            class_counts.columns = ['User Behavior Class', 'Count']

            # Create a styled bar chart
            fig = px.bar(
                class_counts,
                x="User Behavior Class",
                y="Count",
                text="Count",
                title="📊 Distribution of User Behavior Classes",
                color_discrete_sequence=["#00CC96"]
            )

            # Enhance layout aesthetics
            fig.update_traces(
                marker=dict(line=dict(width=1, color='black')),
                textposition='outside'
            )

            fig.update_layout(
                plot_bgcolor='white',
                xaxis=dict(
                    title="User Behavior Class",
                    linecolor='black',
                    showgrid=False
                ),
                yaxis=dict(
                    title="Number of Users",
                    linecolor='black',
                    gridcolor='lightgray'
                ),
                title=dict(
                    font=dict(size=20),
                    x=0.5  # Center the title
                ),
                bargap=0.3
            )

            st.plotly_chart(fig, use_container_width=True)
            
            # Analyze and show insights
            if len(st.session_state.user_data["screen_time"]) > 0:
                avg_screen_time = sum(st.session_state.user_data["screen_time"]) / len(st.session_state.user_data["screen_time"])
                st.subheader("Your Digital Behavior Analysis")
                
                # Classification based on average screen time
                user_class = get_behavior_class(avg_screen_time)
                
                # Compare with dataset
                avg_dataset_screen_time = behavior_df["Screen On Time (hours/day)"].mean()
                
                st.metric(
                    "Your Average Screen Time", 
                    f"{avg_screen_time:.1f} hours",
                    f"{avg_screen_time - avg_dataset_screen_time:.1f} hours compared to average"
                )
                
                # Display user's class
                st.info(f"Based on your screen time, you are classified as a **Class {user_class}** user.")
                
                # Get personalized insights
                insights = analyze_user_data(st.session_state.user_data, behavior_df)
                
                st.subheader("Personalized Insights")
                for insight in insights:
                    st.markdown(f"- {insight}")
                    
                # Show a tip
                tip = get_tip(user_class)
                st.success(f"**Tip for your profile:** {tip}")
            
        except Exception as e:
            st.error(f"Error analyzing dataset: {e}")
            st.info("Please make sure the user behavior dataset is available in the data folder.")

    with tab4:
        st.header("📆 Daily Challenges")

        # --- DAILY CHALLENGE ---
        if st.session_state.get("current_challenge") is None:
            st.session_state.current_challenge = get_daily_challenge()

        with st.expander("📆 Today's Challenge", expanded=True):
            challenge = st.session_state.current_challenge
            st.markdown(f"### {challenge['title']}")
            st.markdown(challenge['description'])
            st.markdown("### Steps to Complete:")
            for i, step in enumerate(challenge['steps'], 1):
                st.markdown(f"{i}. {step}")

            if st.button("✅ I've Completed This Challenge!"):
                st.session_state.user_data["challenges_completed"] += 1
                st.session_state.current_challenge = get_daily_challenge()
                save_user_data(st.session_state.user_data)
                st.success("Great job! Here's a new challenge for you.")
                st.rerun()
        

if __name__ == "__main__":
    # App is run directly by streamlit
    pass