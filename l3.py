def trimmed_mean(row):
    temp = row.copy()
    if len(temp) >= 3:
        temp.sort()
        temp = temp[1:-1]  
    avg = sum(temp) / len(temp)
    return avg


def main():
    import sys
    data = list(map(int, sys.stdin.read().split()))
    ptr = 0
    r = data[ptr]
    c = data[ptr+1]
    k = data[ptr+2]
    ptr += 3

    scores = []
    for _ in range(r):
        one_row = data[ptr:ptr+c]
        ptr += c
        scores.append(one_row)

    
    row_means = []
    for row in scores:
        row_means.append(trimmed_mean(row))

    
    column_means = []
    if r > 0:
        for j in range(c):
            col = [scores[i][j] for i in range(r)]
            column_means.append(sum(col)/len(col))

    
    student_info = []
    for idx in range(r):
        student_info.append((-row_means[idx], idx+1))
    student_info.sort()
    top_ids = []
    for i in range(k):
        if i < len(student_info):
            top_ids.append(student_info[i][1])

    
    full_pass = []
    for sid in range(1, r+1):
        row = scores[sid-1]
        if all(x >= 60 for x in row):
            full_pass.append(sid)

    
    flat = [x for row in scores for x in row]
    max_positions = []
    if r > 0:
        max_val = max(flat)
        for i in range(r):
            for j in range(c):
                if scores[i][j] == max_val:
                    max_positions.append((i+1, j+1))

    if r == 0:
        print("row_means NONE")
        print("column_means NONE")
        print(f"top_ids {top_ids}")
        print(f"full_pass {full_pass}")
        print(f"max_positions {max_positions}")
    else:
        
        rm_str = " ".join(f"{v:.2f}" for v in row_means)
        print(f"row_means {rm_str}")
        # 格式化column_means
        cm_str = " ".join(f"{v:.2f}" for v in column_means)
        print(f"column_means {cm_str}")
        print(f"top_ids {top_ids}")
        print(f"full_pass {full_pass}")
        print(f"max_positions {max_positions}")


if __name__ == "__main__":
    main()
