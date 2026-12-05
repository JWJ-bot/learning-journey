def score_to_gpa(score):
    if score >= 90:
        return 4.0
    elif score < 60:
        return 0.0
    else:
        # 89 →3.9，88→3.8……
        gpa = 4.0 - (90 - score) * 0.1
        return gpa

# 调用：98，93，89，73，66
test = [98, 93, 89, 73, 66]
for s in test:
    g = score_to_gpa(s)
    print(f"分数{s} → 绩点{g:.1f}")
