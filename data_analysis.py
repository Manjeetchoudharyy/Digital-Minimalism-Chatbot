import pandas as pd

def get_behavior_class(screen_time):
    """
    Classify user behavior based on screen time
    
    Args:
        screen_time (float): User's screen time in hours
        
    Returns:
        int: Behavior class (1-5)
    """
    if screen_time < 2:
        return 1  # Minimal User
    elif screen_time < 4:
        return 2  # Light User
    elif screen_time < 6:
        return 3  # Moderate User
    elif screen_time < 8:
        return 4  # Heavy User
    else:
        return 5  # Excessive User

def analyze_user_data(user_data, behavior_df):
    """
    Analyze user data and provide insights
    
    Args:
        user_data (dict): The user's data
        behavior_df (DataFrame): The behavior dataset
        
    Returns:
        list: List of insights
    """
    insights = []
    
    # Get average screen time
    if user_data["screen_time"]:
        avg_screen_time = sum(user_data["screen_time"]) / len(user_data["screen_time"])
        
        # Compare with dataset
        avg_dataset_screen_time = behavior_df["Screen On Time (hours/day)"].mean()
        
        if avg_screen_time > avg_dataset_screen_time:
            insights.append(f"Your average screen time ({avg_screen_time:.1f} hours) is higher than the average user ({avg_dataset_screen_time:.1f} hours).")
        else:
            insights.append(f"Your average screen time ({avg_screen_time:.1f} hours) is lower than the average user ({avg_dataset_screen_time:.1f} hours).")
        
        # Analyze trend
        if len(user_data["screen_time"]) > 1:
            first_half = user_data["screen_time"][:len(user_data["screen_time"])//2]
            second_half = user_data["screen_time"][len(user_data["screen_time"])//2:]
            
            first_avg = sum(first_half) / len(first_half)
            second_avg = sum(second_half) / len(second_half)
            
            if second_avg < first_avg:
                insights.append(f"Great progress! Your screen time has decreased by {first_avg - second_avg:.1f} hours on average.")
            elif second_avg > first_avg:
                insights.append(f"Your screen time has increased by {second_avg - first_avg:.1f} hours on average. Let's work on strategies to reduce it.")
            else:
                insights.append("Your screen time has remained stable. Let's find ways to gradually reduce it.")
    
    # Analyze behavior class
    user_class = user_data.get("behavior_class", 3)
    class_count = behavior_df["User Behavior Class"].value_counts(normalize=True) * 100
    
    insights.append(f"You're in Class {user_class}, which represents about {class_count.get(user_class, 20):.1f}% of users.")
    
    # Analyze app usage
    if user_data["apps"]:
        app_list = []
        for apps_entry in user_data["apps"]:
            app_list.extend([app.strip().lower() for app in apps_entry.split(",")])
        
        # Count app occurrences
        from collections import Counter
        app_counter = Counter(app_list)
        most_common = app_counter.most_common(1)
        
        if most_common:
            insights.append(f"Your most frequently mentioned app is {most_common[0][0]}. Consider setting specific usage limits for this app.")
    
    # Add insights based on the dataset
    if user_class > 3:  # For heavy/excessive users
        # Find similar users in the dataset
        similar_users = behavior_df[behavior_df["User Behavior Class"] == user_class]
        
        if not similar_users.empty:
            # Data usage insight
            avg_data_usage = similar_users["Data Usage (MB/day)"].mean()
            insights.append(f"Users with similar screen time habits use an average of {avg_data_usage:.0f} MB of data daily.")
            
            # App count insight
            avg_app_count = similar_users["Number of Apps Installed"].mean()
            insights.append(f"Users in your category typically have {avg_app_count:.0f} apps installed. Consider digital decluttering.")
            
            # Battery drain insight
            avg_battery = similar_users["Battery Drain (mAh/day)"].mean()
            insights.append(f"Your usage pattern typically drains around {avg_battery:.0f} mAh of battery per day.")
    
    return insights