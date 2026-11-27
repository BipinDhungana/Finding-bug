# from tabulate import tabulate

## Asking user for the inputss
project_name = input("Enter the project Name :::")
bug_id = int(input("Enter the bug id :::"))
bug_description = input("Enter the bug description :::")

## handling the range for the number between 1-5
bug_severity_score = int(input("Enter the bug severity score::"))
if bug_severity_score in range(1,6):
    print('Bug Severity ::', bug_severity_score)
else:
    print("Please ..Enter the number ranging between 1-5")

## asking for the estimated hours to fix the bugg

estimated_hours_to_fix = int(input("Enter the estimated hours to fix the bugg:::"))
developer_hourly_rate = float(input("Enter the developers hourly rate ::"))

# checking for the boolean yes or noo reproducible handling the rproducible or not

reproducible = input("Is the bug reproducible? yes or no::").lower()
if reproducible == "yes":
    print("Bug is reproducible !!!")
elif reproducible == "no":
    print("Bug is not reproducible !!!")
else :
    print("Please Enter yes or no only :: Thank you ..")



## calculating the estimatedd cost fixingg formulaa
estimated_fixing_cost = estimated_hours_to_fix * developer_hourly_rate

## testing time calculationn
testing_time = 0.25 * estimated_hours_to_fix

## calculatiing the total estimated development time and costt, with testingg
total_estimated_development_tandc_with_testing = estimated_fixing_cost + testing_time

## handling the bug critical, fixing bug greater, total more than 8;::
if bug_severity_score >= 4 and estimated_hours_to_fix > 8 and estimated_fixing_cost > 1000:
    print("The bug requires urgent attention  (critical and reproducible).") 

## to display bug reportt with f stringss
print("------------Bug Report--------------- ")
print(f"Project name:: {project_name}")
print(f"Project bug_id:: {bug_id}")
print(f"Project bug_description:: {bug_description}")
print(f"bug_severity_score::  {bug_severity_score}")
print(f"estimated_hours_to_fix::  {estimated_hours_to_fix}")
print(f"developer_hourly_rate::  {developer_hourly_rate}")
print(f"estimated_fixing_cost::  {estimated_fixing_cost}")
print(f"total_estimated_development_t&c_with_testing::  {total_estimated_development_tandc_with_testing}")



















































# project_details = [
#     ["Project Name:", project_name],
#     ["Project bug_id:", bug_id],
#     ["Project Name:", project_name],
#     ["Project Name:", project_name],
#     ["Project Name:", project_name],
#     ["Project Name:", project_name],
#     ["Project Name:", project_name],
#     ["Project Name:", project_name],
# ]

# print(tabulate(
#     project_details,
#     headers=['project Details', "Values"],
#     tablefmt='grid'
# ))





