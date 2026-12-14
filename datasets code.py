import pandas as pd
import random
from datetime import datetime, timedelta

print("Generating production-ready railway datasets...")

# ----------------------------------------------------
# 1. GENERATE TRACK TOPOLOGY
# ----------------------------------------------------
segments = []
lines = ["North_Corridor", "South_Line", "East_Freight_Loop", "Metro_Link"]

for i in range(1, 21):  # 20 distinct track segments
    line = random.choice(lines)
    segments.append({
        "segment_id": f"SEG_{100 + i}",
        "line_name": line,
        "length_km": round(random.uniform(5.0, 25.0), 1),
        "max_speed_kmh": random.choice([60, 80, 120, 160]),
        "tracks_count": random.choice([1, 2]),  # 1 = Single track, 2 = Double track
        "signal_system": random.choice(["Auto_Block", "ETCS_L2"])
    })

df_topology = pd.DataFrame(segments)
df_topology.to_csv("track_topology.csv", index=False)

# ----------------------------------------------------
# 2. GENERATE MASTER TRAIN SCHEDULES (Hundreds of Runs)
# ----------------------------------------------------
train_schedules = []
train_types = ["Express_Passenger", "Local_Commuter", "Heavy_Freight"]
start_date = datetime(2026, 10, 1, 0, 0)  # Simulated target schedule date

for train_num in range(1001, 1151):  # 150 unique train operations
    t_type = random.choice(train_types)
    assigned_line = random.choice(lines)
    
    # Get segments belonging to this line
    line_segs = df_topology[df_topology["line_name"] == assigned_line]["segment_id"].tolist()
    if not line_segs:
        continue
        
    # Pick a random window for the train's journey
    current_time = start_date + timedelta(minutes=random.randint(0, 1340))
    
    # Simulate the train passing through a few consecutive segments
    for step, seg in enumerate(random.sample(line_segs, min(len(line_segs), 3))):
        duration = random.randint(20, 45)
        arr_time = current_time
        dep_time = current_time + timedelta(minutes=duration)
        
        train_schedules.append({
            "train_id": f"TRN_{train_num}",
            "train_type": t_type,
            "line_name": assigned_line,
            "segment_id": seg,
            "sequence_order": step + 1,
            "scheduled_arrival": arr_time.strftime("%Y-%m-%d %H:%M"),
            "scheduled_departure": dep_time.strftime("%Y-%m-%d %H:%M"),
            "priority_level": 1 if "Express" in t_type else (2 if "Local" in t_type else 3)
        })
        current_time = dep_time + timedelta(minutes=5) # 5 min gap to next segment

df_schedules = pd.DataFrame(train_schedules)
df_schedules.to_csv("train_schedules.csv", index=False)

# ----------------------------------------------------
# 3. GENERATE MAINTENANCE SAFETY PROTOCOLS
# ----------------------------------------------------
maintenance_rules = [
    {"task_type": "Track_Grinding", "min_duration_hours": 4, "safety_buffer_mins": 30, "crew_size": 6, "night_prefered": True},
    {"task_type": "Signal_Calibration", "min_duration_hours": 2, "safety_buffer_mins": 15, "crew_size": 2, "night_prefered": False},
    {"task_type": "Tie_Replacement", "min_duration_hours": 6, "safety_buffer_mins": 45, "crew_size": 8, "night_prefered": True},
    {"task_type": "Routine_Visual_Inspection", "min_duration_hours": 1, "safety_buffer_mins": 10, "crew_size": 2, "night_prefered": False}
]

df_rules = pd.DataFrame(maintenance_rules)
df_rules.to_csv("maintenance_rules.csv", index=False)

print("Dataset generation complete! Generated files:")
print(" -> track_topology.csv")
print(" -> train_schedules.csv")
print(" -> maintenance_rules.csv")
