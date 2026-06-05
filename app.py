import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import os

# Page configuration
st.set_page_config(
    page_title="Mess Waste Management - IIT Mandi",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #6B7280;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #F3F4F6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
    .stMetric {
        background-color: #F8FAFC;
        padding: 1rem;
        border-radius: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">🍽️ Mess Waste Management System</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">IIT Mandi Hostel Mess | 244 Students</p>', unsafe_allow_html=True)

st.divider()

# Current date and meal info
col1, col2, col3 = st.columns(3)

current_hour = datetime.now().hour
if 6 <= current_hour < 10:
    current_meal = "🍳 Breakfast"
elif 12 <= current_hour < 15:
    current_meal = "🍛 Lunch"
elif 19 <= current_hour < 22:
    current_meal = "🍽️ Dinner"
else:
    current_meal = "⏰ No meal time"

with col1:
    st.info(f"📅 **Date:** {datetime.now().strftime('%A, %B %d, %Y')}")

with col2:
    st.info(f"🕐 **Time:** {datetime.now().strftime('%I:%M %p')}")

with col3:
    st.info(f"🍴 **Current Meal:** {current_meal}")

st.divider()

# Quick Stats Section
st.subheader("📊 Quick Overview")

# Create sample data if files don't exist or are empty
def get_quick_stats():
    # Default values
    stats = {
        "total_students": 244,
        "today_attendance": 187,
        "today_waste": 12.5,
        "monthly_savings": 15420,
        "avg_rating": 4.2
    }
    
    # Try to read from CSV files if they exist
    try:
        waste_file = "data/waste_logs.csv"
        if os.path.exists(waste_file):
            df = pd.read_csv(waste_file)
            if len(df) > 0:
                today = datetime.now().strftime('%Y-%m-%d')
                today_waste = df[df['date'] == today]['quantity_wasted'].sum()
                if today_waste > 0:
                    stats["today_waste"] = today_waste
    except:
        pass
    
    return stats

stats = get_quick_stats()

# Display metrics
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        label="👥 Total Students",
        value=stats["total_students"]
    )

with col2:
    st.metric(
        label="✅ Today's Attendance",
        value=stats["today_attendance"],
        delta=f"{round(stats['today_attendance']/stats['total_students']*100, 1)}%"
    )

with col3:
    st.metric(
        label="🗑️ Today's Waste",
        value=f"{stats['today_waste']} kg",
        delta="-23% vs avg",
        delta_color="inverse"
    )

with col4:
    st.metric(
        label="💰 Monthly Savings",
        value=f"₹{stats['monthly_savings']:,}"
    )

with col5:
    st.metric(
        label="⭐ Avg Rating",
        value=f"{stats['avg_rating']}/5"
    )

st.divider()

# Today's Menu Preview
st.subheader("🍽️ Today's Menu")

# Get day of week
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
today_day = days[datetime.now().weekday()]

# Menu data (from your provided menu)
menu_data = {
    "Monday": {
        "Breakfast": ["Aloo Onion Paratha", "Chutney", "Curd", "Milk (200ml)", "Bread & Butter/Jam", "Sprouts"],
        "Lunch": ["Rajma", "Cabbage-Matar", "Jeera Rice", "Roti", "Green Salad", "Lemon + Pickle"],
        "Dinner": ["Sarson Ka Saag", "Dal Tadka", "Rice Kheer", "Roti", "Rice", "Green Salad"]
    },
    "Tuesday": {
        "Breakfast": ["Poori Chana", "Halwa", "Daliya/Milk", "Bread & Butter/Jam", "Sprouts"],
        "Lunch": ["Mix Dal", "Veg Kofta", "Roti", "Rice", "Green Salad", "Lemon + Pickle"],
        "Dinner": ["Lauki Chana", "Dal Makhni", "Motichur Laddu", "Roti", "Rice", "Green Salad"]
    },
    "Wednesday": {
        "Breakfast": ["Mix Paratha", "Dhaniya Chutney", "Curd", "Milk (200ml)", "Fruits/2 Eggs", "Sprouts"],
        "Lunch": ["Kadhi Pakora", "Aloo Zeera", "Masala Papad/Fryums", "Roti", "Rice", "Green Salad"],
        "Dinner": ["Paneer Do Pyaza/Chicken Curry", "Dal Fry", "Sooji Ka Halwa", "Roti", "Rice", "Green Salad"]
    },
    "Thursday": {
        "Breakfast": ["Idli", "Sambhar & Chutney", "Daliya/Milk", "Fruits/2 Eggs", "Bread & Butter/Jam", "Sprouts"],
        "Lunch": ["Sitafal", "White Chole", "Poori", "Massala Chaach", "Rice", "Green Salad"],
        "Dinner": ["Mix Veg", "Black Masoor Dal", "Gulab Jamun/Rassgulla", "Roti", "Rice", "Green Salad"]
    },
    "Friday": {
        "Breakfast": ["Uttapam", "Sambhar", "Chutney", "Daliya/Milk", "Fruits/Omelette", "Sprouts"],
        "Lunch": ["Aloo Gazar Gobhi", "Moong Masoor Dal", "Rice", "Roti", "Bundi Raita", "Green Salad"],
        "Dinner": ["Palak Paneer/Egg Curry", "Roongi Dal", "Balushaai", "Roti", "Rice", "Green Salad"]
    },
    "Saturday": {
        "Breakfast": ["Methi/Palak Paratha", "Aloo Tamatar Sabji", "Milk (200ml)", "2 Banana/2 Eggs", "Sprouts"],
        "Lunch": ["Dry Paneer Bhurji/Egg Bhurji", "Chana Dal", "Rice", "Roti", "Green Salad", "Lemon + Pickle"],
        "Dinner": ["Aloo Matar", "Arher Dal", "Garam Sewayi", "Roti", "Rice", "Green Salad"]
    },
    "Sunday": {
        "Breakfast": ["Masala Onion Dosa", "Sambhar", "Coconut Chutney", "Daliya/Milk", "Sprouts"],
        "Lunch": ["Bhature", "Chole", "Green Chutney", "Fried Masala Roti", "Khichdi", "Salad", "Butter Milk"],
        "Dinner": ["Paneer Biryani/Chicken Biryani", "Aloo Soyabean", "Ice-Cream/Gajar Ka Halwa", "Roti", "Green Salad"]
    }
}

# Display today's menu
if today_day in menu_data:
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 🍳 Breakfast")
        for item in menu_data[today_day]["Breakfast"]:
            st.markdown(f"- {item}")
    
    with col2:
        st.markdown("### 🍛 Lunch")
        for item in menu_data[today_day]["Lunch"]:
            st.markdown(f"- {item}")
    
    with col3:
        st.markdown("### 🍽️ Dinner")
        for item in menu_data[today_day]["Dinner"]:
            st.markdown(f"- {item}")

st.divider()

# Navigation Guide
st.subheader("🧭 Quick Navigation")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown("""
    ### 📊 Dashboard
    View detailed analytics and KPIs
    """)

with col2:
    st.markdown("""
    ### 📝 Log Waste
    Record daily food waste
    """)

with col3:
    st.markdown("""
    ### 🍽️ Menu
    View weekly menu & book meals
    """)

with col4:
    st.markdown("""
    ### 📈 Analytics
    Deep dive into waste patterns
    """)

with col5:
    st.markdown("""
    ### ⭐ Feedback
    Rate meals & give feedback
    """)

# Sidebar
st.sidebar.title("🍽️ Navigation")
st.sidebar.info("Use the sidebar to navigate between different pages of the application.")

st.sidebar.divider()

st.sidebar.markdown("### 📌 Quick Info")
st.sidebar.markdown(f"**Today:** {today_day}")
st.sidebar.markdown(f"**Total Students:** 244")
st.sidebar.markdown(f"**Mess Timing:**")
st.sidebar.markdown("- Breakfast: 7:30 - 9:30 AM")
st.sidebar.markdown("- Lunch: 12:30 - 2:30 PM")
st.sidebar.markdown("- Dinner: 7:30 - 9:30 PM")

st.sidebar.divider()

st.sidebar.markdown("### 🛠️ Developed for")
st.sidebar.markdown("AI & Automation Class")
st.sidebar.markdown("IIT Mandi")

# Footer
st.divider()
st.markdown("""
<div style="text-align: center; color: #6B7280; padding: 1rem;">
    Made with ❤️ for IIT Mandi Hostel Mess | Food Waste Management System
</div>
""", unsafe_allow_html=True)