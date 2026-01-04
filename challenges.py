import random

def get_daily_challenge():
    """
    Get a random daily challenge for the user
    
    Returns:
        dict: Challenge with title, description, and steps
    """
    challenges = [
        {
            "title": "Morning Mindfulness",
            "description": "Start your day with intention rather than immediately checking your phone.",
            "steps": [
                "Set your phone to Do Not Disturb mode before bed",
                "When you wake up, wait 30 minutes before checking any apps",
                "Use this time for a mindful activity instead (stretching, meditation, or journaling)",
                "Notice how this affects your mood and focus throughout the day"
            ]
        },
        {
            "title": "App Decluttering",
            "description": "Clear digital clutter to reduce temptation and distraction.",
            "steps": [
                "Look through all your installed apps",
                "Identify at least 3 apps you rarely use",
                "Uninstall these apps or move them to a folder on your last screen",
                "Notice which apps you miss and which you don't even think about"
            ]
        },
        {
            "title": "Notification Detox",
            "description": "Reduce the constant pull on your attention from notifications.",
            "steps": [
                "Open your notification settings",
                "Turn off notifications for all non-essential apps",
                "For essential apps, limit notification types (e.g., only direct messages)",
                "Experience the difference in your focus and attention spans"
            ]
        },
        {
            "title": "Screen-Free Meal",
            "description": "Practice being fully present during meals without digital distractions.",
            "steps": [
                "Choose one meal today to be completely screen-free",
                "Place all devices in another room during this meal",
                "Pay attention to the flavors, textures, and experience of eating",
                "Notice if you feel more satisfied or mindful during and after eating"
            ]
        },
        {
            "title": "Social Media Time Box",
            "description": "Set boundaries around social media usage to prevent endless scrolling.",
            "steps": [
                "Choose a specific time limit for social media today (e.g., 30 minutes)",
                "Set a timer when you start browsing",
                "When the timer ends, close all social apps completely",
                "Reflect on whether you got the same value in a shorter time"
            ]
        },
        {
            "title": "Digital Sunset",
            "description": "Improve sleep and evening relaxation by reducing blue light exposure.",
            "steps": [
                "Stop using all screens 1 hour before bedtime",
                "Enable night mode/blue light filters on devices you must use",
                "Replace scrolling with a relaxing non-digital activity",
                "Notice any differences in your sleep quality"
            ]
        },
        {
            "title": "Analog Alternative",
            "description": "Rediscover non-digital alternatives to common digital activities.",
            "steps": [
                "Choose one digital activity you do daily (reading news, notes, etc.)",
                "Find an analog alternative (physical newspaper, paper notebook)",
                "Use the analog version exclusively today",
                "Compare the experience and how it affects your focus"
            ]
        },
        {
            "title": "Airplane Mode Blocks",
            "description": "Create focused time blocks free from digital interruptions.",
            "steps": [
                "Schedule three 1-hour blocks throughout your day",
                "During these times, put your phone in airplane mode",
                "Focus on a single task or activity during each block",
                "Notice how uninterrupted time affects your productivity"
            ]
        },
        {
            "title": "Conscious Consumption",
            "description": "Be more intentional about the digital content you consume.",
            "steps": [
                "Before opening any content app today, pause and ask 'Why am I opening this?'",
                "Set a specific goal for each session (e.g., check specific updates, respond to messages)",
                "Close the app once you've accomplished your goal",
                "Track how many times you catch yourself opening apps without a clear purpose"
            ]
        },
        {
            "title": "Digital Sabbatical",
            "description": "Experience a short break from all non-essential digital activities.",
            "steps": [
                "Choose a 4-hour block today for your digital sabbatical",
                "Turn off all devices or set them to Do Not Disturb",
                "Engage only in offline activities during this time",
                "Reflect on how it feels to be fully disconnected"
            ]
        }
    ]
    
    return random.choice(challenges)

def get_tip(user_class):
    """
    Get a tip appropriate for the user's behavior class
    
    Args:
        user_class (int): The user's behavior class (1-5)
        
    Returns:
        str: A digital wellness tip
    """
    tips_by_class = {
        1: [  # Minimal User
            "You're already doing great with minimal screen time! Focus on quality of use rather than quantity.",
            "Try designating specific times for checking messages to maintain your excellent habits.",
            "Consider using your minimal screen habits to help friends or family who may be struggling."
        ],
        2: [  # Light User
            "Consider batching notifications to check only a few times per day.",
            "Try the 20-20-20 rule: every 20 minutes, look at something 20 feet away for 20 seconds to reduce eye strain.",
            "Your light usage is healthy! Focus on maintaining boundaries with work communications."
        ],
        3: [  # Moderate User
            "Try grayscale mode on your phone to make apps less visually appealing and reduce usage.",
            "Set app limits for your most-used applications to keep your usage in check.",
            "Consider a 'no phones in the bedroom' rule to improve sleep and morning routines."
        ],
        4: [  # Heavy User
            "Use the 'Pickup' tracking feature on your phone to become aware of how often you check it.",
            "Try the 'out of sight, out of mind' approach - keep your phone in another room during focused work.",
            "Consider blocking your most distracting apps during your most productive hours."
        ],
        5: [  # Excessive User
            "Start with small wins: choose one hour each day to be completely screen-free.",
            "Use app blockers to restrict access to your most time-consuming apps during certain hours.",
            "Create physical barriers to usage - like putting your phone in a drawer or time-lock container.",
            "Consider writing down why you're reaching for your phone each time to identify triggers."
        ]
    }
    
    # Default to moderate tips if class is invalid
    return random.choice(tips_by_class.get(user_class, tips_by_class[3]))