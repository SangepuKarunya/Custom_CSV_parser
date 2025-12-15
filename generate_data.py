def generate_csv(file_path, rows=10000):
    with open(file_path, 'w') as f:
        f.write("name,age,city,score,remarks\n")
        for i in range(rows):
            f.write(f"User{i},{20+i%10},City{i%5},{i%100},Good\n")

generate_csv("test.csv")
