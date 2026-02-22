def compare_files(file1, file2):
    with open(file1, 'r') as f1, open(file2, 'r') as f2:
        lines1 = f1.readlines()
        lines2 = f2.readlines()

    max_len = max(len(lines1), len(lines2))

    print("\nComparing files...\n")

    for i in range(max_len):
        line1 = lines1[i].strip() if i < len(lines1) else "<no line>"
        line2 = lines2[i].strip() if i < len(lines2) else "<no line>"

        if line1 != line2:
            print(f"Difference at line {i+1}:")
            print(f"  File A: {line1}")
            print(f"  File B: {line2}")
            print()

    print("Comparison complete.\n")


if __name__ == "__main__":
    compare_files("fileA.txt", "fileB.txt")