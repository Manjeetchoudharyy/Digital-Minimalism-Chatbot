import streamlit as st
from utils import save_user_data
from data_analysis import get_behavior_class

def show_onboarding():
    """
    Display the onboarding flow to collect initial user data
    """
    st.title("Welcome to Your Digital Minimalism Coach!")
    st.markdown("""
    I'm here to help you develop healthier digital habits and reduce screen time.
    Let's start by understanding your current digital behavior.
    """)
    
    with st.form("onboarding_form"):
        st.subheader("📱 Tell me about your digital habits")
        
        # Collect screen time
        screen_time = st.number_input(
            "What's your daily average screen time (in hours)?",
            min_value=0.0,
            max_value=24.0,
            value=4.0,
            step=0.5,
            help="Include all device usage (phone, tablet, computer)"
        )
        
        # Collect most used apps
        apps = st.text_input(
            "Which 2-3 apps do you spend the most time on? (comma-separated)",
            placeholder="e.g., Instagram, YouTube, Twitter",
            help="These are the apps we'll focus on managing"
        )
        
        # Collect feelings about usage
        feelings = st.select_slider(
            "How do you feel about your current phone usage?",
            options=["Very Unhappy", "Unhappy", "Neutral", "Happy", "Very Happy"],
            value="Neutral",
            help="Be honest! This helps us understand your relationship with technology"
        )
        
        # Submit button
        submitted = st.form_submit_button("Let's Get Started!")
        
        if submitted:
            if not apps:
                st.error("Please fill in all the fields to continue.")
            else:
                # Store user data in session state
                st.session_state.user_data["screen_time"] = [screen_time]
                st.session_state.user_data["apps"] = [apps]
                st.session_state.user_data["feelings"] = [feelings]
                
                # Set behavior class based on screen time
                st.session_state.user_data["behavior_class"] = get_behavior_class(screen_time)
                
                # Mark as onboarded
                st.session_state.user_onboarded = True
                
                # Save user data
                save_user_data(st.session_state.user_data)
                
                st.success("Profile created successfully! Let's begin your digital minimalism journey.")
                st.rerun()
    
    # Add some motivational content at the bottom
    st.markdown("---")
    st.markdown("""
    ### Why Digital Minimalism Matters
    
    In today's hyperconnected world, our attention is constantly being pulled in multiple directions by notifications, endless feeds, and addictive app designs.
    
    Digital Minimalism is about being intentional with your technology use, focusing on the tools that bring real value to your life, and reducing digital clutter.
    
    **Benefits you might experience:**
    - Improved focus and productivity
    - Better sleep quality
    - Reduced anxiety and FOMO
    - More time for real-world connections
    - Greater mindfulness and presence
    """)