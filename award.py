#Pseudocode:

#Create a program that determines the award a person competing in a triathlon will receive based on their finishing time.
#Ask the user to enter their finishing time for swimming, cycling and running in minutes using the input() method.
#Store the times in variables called swim_time, cycle_time and run_time.
#Calculate the total time by adding swim_time, cycle_time and run_time.
#If the total time is between 0-100 minutes, output "Provincial colours"
#If the total time is between 101-105 minutes, output "Provincial half colours"
#If the total time is between 106-110 minutes, output "Provincial scroll"
#If the total time is more than 111 minutes, output "No award"
#Display award

#Python:

#Ask the user to enter their finishing time for swimming, cycling and running in minutes using the input() method
swim_time = float(input("Please enter your swimming time in minutes: "))
cycle_time = float(input("Please enter your cycling time in minutes: "))
run_time = float(input("Please enter your running time in minutes: "))

#Calculate the total time by adding swim_time, cycle_time and run_time
total_time = swim_time + cycle_time + run_time

#Determine the award based on the total time
if total_time <= 100:
    award = "Provincial colours"

elif total_time <= 105:
    award = "Provincial half colours"

elif total_time <= 110:
    award = "Provincial scroll"

else:
    award = "No award"

#Display award
    print("Your award is:", award)
   




