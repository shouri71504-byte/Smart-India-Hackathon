import os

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

tracks_data = (
    "segment_id,segment_name,line_name,max_speed_kmh,status\n"
    "SEG_101,North Corridor Sector 1,North Line,160,Operational\n"
    "SEG_102,North Corridor Sector 2,North Line,160,Operational\n"
    "SEG_103,East Junction Main,East Line,120,Operational\n"
    "SEG_104,West Coast Pass,West Line,200,Operational\n"
    "SEG_105,Central Hub Transitway,Central Line,140,Operational\n"
    "SEG_106,South Sector Bypass,South Line,100,Under Maintenance\n"
)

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

with open("trains.csv", "w", encoding="utf-8") as f: f.write(trains_data)
with open("tracks.csv", "w", encoding="utf-8") as f: f.write(tracks_data)
with open("schedules.csv", "w", encoding="utf-8") as f: f.write(schedules_data)

print("✨ Success! 3 clean CSV files have been created without Excel bugs.")
