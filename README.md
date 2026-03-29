# Security Log Analyzer

## About this project

During my internship, I worked with system logs and noticed that identifying suspicious activity manually can be difficult when there is a lot of data.

So I built this small project to analyze login logs and detect users with repeated failed login attempts.

## What this project does

- Reads login data from a CSV file  
- Filters failed login attempts  
- Counts how many times each user failed  
- Flags users with multiple failures  
- Generates a report  

## Tech used

Python  
Pandas  

## How to run

Run the script using:

python analyzer.py

## Output

- Displays summary in console  
- Shows suspicious users  
- Generates a report file  

## What I learned

- Working with real-world data  
- Using Python for data analysis  \
- 
- Identifying patterns in datasets

## Future Improvements
- Add real-time log monitoring  
- Build a simple dashboard  
- Improve detection logic  
