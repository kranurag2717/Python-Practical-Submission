# Name: YOUR NAME | Roll No: YOUR ROLL NUMBER | Unit: 1 | Question: 1.3
def letter_grade(percentage):
    if percentage >= 90: return "A"
    if percentage >= 75: return "B"
    if percentage >= 60: return "C"
    if percentage >= 40: return "D"
    return "F"

def main():
    students = []
    n = int(input("Number of students: "))
    if n <= 0:
        print("Enter at least one student.")
        return

    for _ in range(n):
        roll = input("\nRoll number: ").strip()
        name = input("Name: ").strip()
        marks = tuple(float(input(f"Marks in subject {i+1} (0-100): ")) for i in range(4))
        if any(mark < 0 or mark > 100 for mark in marks):
            print("Marks must be between 0 and 100. Re-enter this student.")
            continue
        students.append((roll, name, marks))

    if not students:
        print("No valid student records.")
        return

    results = []
    for roll, name, marks in students:
        total = sum(marks)
        percentage = total / 4
        results.append((roll, name, marks, total, percentage, letter_grade(percentage)))

    print("\nROLL  NAME                 TOTAL  PERCENT  GRADE")
    for roll, name, marks, total, pct, grade in results:
        print(f"{roll:<5} {name:<20} {total:>5.1f}  {pct:>6.2f}%   {grade}")

    topper = max(results, key=lambda r: r[4])
    lowest = min(results, key=lambda r: r[4])
    averages = [sum(r[2][i] for r in results) / len(results) for i in range(4)]
    passed_all = sum(all(mark >= 40 for mark in r[2]) for r in results)
    ranking = tuple(r[1] for r in sorted(results, key=lambda r: r[4], reverse=True))

    print("\nClass topper:", topper[1], f"({topper[4]:.2f}%)")
    print("Lowest scorer:", lowest[1], f"({lowest[4]:.2f}%)")
    print("Subject-wise averages:", [round(x, 2) for x in averages])
    print("Students passing all subjects:", passed_all)
    print("Ranked tuple of names:", ranking)

if __name__ == "__main__":
    main()
