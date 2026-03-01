from processing import total_salary

count, total, average = total_salary("salaries.txt")

print (f"Total employees: {count:,}")
print (f"Total salary: {total:,}")
print (f"Average salary: {average:,}")