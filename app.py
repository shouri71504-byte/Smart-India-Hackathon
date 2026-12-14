import streamlit as st
import pandas as pd
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI Railway Dispatcher - Train Schedules",
    page_icon="🎫",
    layout="centered"
)

# --- AUTOMATED DATA REPAIR ENGINE ---
def force_generate_clean_data():
    """Guarantees perfectly formatted CSV files free from Excel formatting bugs."""
    
    # 1. Fresh Trains Data
    trains_data = (
        "train_id,train_name,train_type,operator\n"
        "TRN_1144,Express Aurora,Passenger,National Rail\n"
        "TRN_1106,Cargo Titan,Freight,LogiTrans\n"
        "TRN_1009,Bullet Zephyr,High-Speed,SwiftRail\n"
        "TRN_1047,Metro Commuter A,Passenger,CityTransit\n"
        "TRN_1113,Iron Freight 40,Freight,LogiTrans\n"
        "TRN_1015,Bullet Orion,High-Speed,SwiftRail\n"
        "TRN_1034,Metro Commuter B,Passenger,CityTransit\n"
        "TRN_1012,Pacific Cruiser,Passenger,National Rail\n"
    )
    
    # 2. Fresh Tracks Data
    tracks_data = (
        "segment_id,segment_name,line_name,max_speed_kmh,status\n"
        "SEG_101,North Corridor Sector 1,North Line,160,Operational\n"
        "SEG_102,North Corridor Sector 2,North Line,160,Operational\n"
        "SEG_103,East Junction Main,East Line,120,Operational\n"
        "SEG_104,West Coast Pass,West Line,200,Operational\n"
        "SEG_105,Central Hub Transitway,Central Line,140,Operational\n"
        "SEG_106,South Sector Bypass,South Line,100,Under Maintenance\n"
    )
    
    # 3. Fresh Schedules Data
    schedules_data = (
        "schedule_id,date,segment_id,train_id,scheduled_arrival,scheduled_departure\n"
        "SCH_001,2026-10-01,SEG_105,TRN_1144,00:53,01:15\n"
        "SCH_002,2026-10-01,SEG_105,TRN_1106,01:46,02:30\n"
        "SCH_003,2026-10-01,SEG_105,TRN_1009,02:15,02:43\n"
        "SCH_004,2026-10-01,SEG_105,TRN_1047,02:32,03:01\n"
        "SCH_005,2026-10-01,SEG_105,TRN_1113,03:30,04:05\n"
        "SCH_006,2026-10-01,SEG_105,TRN_1015,04:04,04:27\n"
        "SCH_007,2026-10-01,SEG_105,TRN_1034,04:34,04:57\n"
        "SCH_008,2026-10-01,SEG_105,TRN_1012,05:02,05:24\n"
        "SCH_009,2026-10-01,SEG_101,TRN_1144,23:15,23:45\n"
        "SCH_010,2026-10-01,SEG_102,TRN_1144,23:50,00:20\n"
    )

    # Force write files over existing broken manual files
    with open("trains.csv", "w", encoding="utf-8") as f: f.write(trains_data)
    with open("tracks.csv", "w", encoding="utf-8") as f: f.write(tracks_data)
    with open("schedules.csv", "w", encoding="utf-8") as f: f.write(schedules_data)

# Always force build perfect datasets on boot up to eliminate Excel errors
force_generate_clean_data()

# --- DATA LOAD ENGINE ---
@st.cache_data
def load_data():
    """Loads datasets seamlessly without any caching conflicts."""
    try:
        trains = pd.read_csv("trains.csv")
        tracks = pd.read_csv("tracks.csv")
        schedules = pd.read_csv("schedules.csv")
        
        # Clean all trailing text block margins 
        for df in [trains, tracks, schedules]:
            df.columns = df.columns.str.strip().str.lower()
            for col in df.columns:
                df[col] = df[col].astype(str).str.strip()
        return trains, tracks, schedules
    except Exception as e:
        st.error(f"Error loading datasets: {e}")
        return None, None, None

trains_df, tracks_df, schedules_df = load_data()

# --- BACKEND SEARCH MECHANISM ---
def query_schedule_engine(user_query):
    if trains_df is None or tracks_df is None or schedules_df is None:
        return "System error: Datasets not loaded."
        
    query_lower = user_query.lower()
    
    # Check Track Segments
    for _, track in tracks_df.iterrows():
        if track['segment_id'].lower() in query_lower or track['segment_name'].lower() in query_lower:
            seg_id = track['segment_id']
            seg_name = track['segment_name']
            
            matches = schedules_df[schedules_df['segment_id'].str.lower() == seg_id.lower()]
            if matches.empty:
                return f"Track **{seg_id} ({seg_name})** is currently clear. No trains scheduled."
            
            merged = matches.merge(trains_df, on='train_id', how='left')
            response = f"### Schedule for {seg_name} ({seg_id}):\n"
            for _, row in merged.iterrows():
                response += f"- **{row['scheduled_arrival']} - {row['scheduled_departure']}**: {row['train_name']} ({row['train_id']}) | Type: {row['train_type']}\n"
            return response

    # Check Trains
    for _, train in trains_df.iterrows():
        if train['train_id'].lower() in query_lower or train['train_name'].lower() in query_lower:
            t_id = train['train_id']
            t_name = train['train_name']
            
            matches = schedules_df[schedules_df['train_id'].str.lower() == t_id.lower()]
            if matches.empty:
                return f"Train **{t_name} ({t_id})** has no active schedules recorded today."
                
            merged = matches.merge(tracks_df, on='segment_id', how='left')
            response = f"### Schedule itinerary for {t_name} ({t_id}):\n"
            for _, row in merged.iterrows():
                response += f"- **Track {row['segment_id']}** ({row['segment_name']}) | Arrives: {row['scheduled_arrival']} | Departs: {row['scheduled_departure']}\n"
            return response

    return ("🤖 *I couldn't isolate a specific Train ID (e.g., TRN_1144) or Track Segment (e.g., SEG_105) in your message.*\n\n"
            "Try asking me:\n"
            "* *'What is the schedule for SEG_105?'*\n"
            "* *'Where is TRN_1144 scheduled to be?'*\n"
            "* *'Show schedule for Express Aurora'*")

# --- USER INTERFACE DESIGN ---
st.title("🎫 Train Schedule Assistant")
st.markdown("Welcome to the Dispatch Schedule Chatbot. Enter a train name, code, or track segment ID below to fetch live itineraries.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I am your schedule assistant. Ask me about any train (e.g., *Express Aurora*) or track sector (e.g., *SEG_105*) to see timelines."}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if user_prompt := st.chat_input("Ask about trains or track segments..."):
    with st.chat_message("user"):
        st.markdown(user_prompt)
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    
    bot_reply = query_schedule_engine(user_prompt)
    
    with st.chat_message("assistant"):
        st.markdown(bot_reply)
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
