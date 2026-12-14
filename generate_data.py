import pandas as pd
import random
from datetime import datetime, timedelta

print("Generating production-ready railway datasets...")

# 1. GENERATE TRACK TOPOLOGY
segments = []
lines = ["North_Corridor", "South_Line", "East_Freight_Loop", "Metro_Link"]

for i in range(1, 21):
    line = random.choice(lines)
    segments.append({
        "segment_id": f"SEG_{100 + i}",
        "line_name": line,
        "length_km": round(random.uniform(5.0, 25.0), 1),
        "max_speed_kmh": random.choice([80, 100, 120, 160]),
        "tracks_count": random.choice([1, 2]),
        "signal_system": random.choice(["Auto_Block", "ETCS_L2"])
    })

df_topology = pd.DataFrame(segments)
df_topology.to_csv("track_topology.csv", index=False)

# 2. GENERATE MASTER TRAIN SCHEDULES
train_schedules = []
train_types = ["Express_Passenger", "Local_Commuter", "Heavy_Freight"]
start_date = datetime(2026, 10, 1, 0, 0)

for train_num in range(1001, 1151):
    t_type = random.choice(train_types)
    assigned_line = random.choice(lines)
    
    line_segs = df_topology[df_topology["line_name"] == assigned_line]["segment_id"].tolist()
    if not line_segs:
        continue
        
    current_time = start_date + timedelta(minutes=random.randint(0, 1340))
    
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
        current_time = dep_time + timedelta(minutes=5)

df_schedules = pd.DataFrame(train_schedules)
df_schedules.to_csv("train_schedules.csv", index=False)
print("✅ Datasets successfully generated!")
