import pandas as pd

# loading the data
data = pd.read_csv('logs.csv')

# filtering failed login attempts
failed = data[data['status'] == 'failed']

# counting failures per user
failure_count = failed.groupby('user').size().reset_index(name='fail_count')

# identifying suspicious users
suspicious = failure_count[failure_count['fail_count'] > 2]

print("Total logs:", len(data))
print("Total failed attempts:", len(failed))

print("\nSuspicious users:")
print(suspicious)

# saving output
suspicious.to_csv('report.csv', index=False)
