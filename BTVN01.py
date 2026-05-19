""" 
    nguyên nhân lỗi: do dòng if heart_rate > 100 ở trên dòng elif heart_rate > 120 nên khi chạy test case là 135 thì đã hợp lệ điều kiện của if
    nên sẽ chạy dòng yellow rồi kết thúc if
    để sửa thì nên để heart_rate > 120 ở trên 
"""

print(" --- EMERGENCY TRIAGE SYSTEM --- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

    print("Triage process completed.")