import sys
if len(sys.argv) !=5:
    print("Usage: python detail.py <name> <empid> <salary> <experience>")
    sys.exit(1)
script_name=sys.argv[0]
name=sys.argv[1]
empid=sys.argv[2]
salary=sys.argv[3]
experience=sys.argv[4]
print("scriptn ame is:",script_name)
print("Employee Name is:",name)
print("Employee ID is:",empid)
print("Employee Salary is:",salary)
print("Employee Experience is:",experience)