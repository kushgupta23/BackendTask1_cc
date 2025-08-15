from collections import defaultdict

request_counts = defaultdict(int)
endpoint_counts = defaultdict(int)

with open("timetable.log", "r") as file1:
    for line in file1:
        parts = line.strip().split()

        if len(parts)==7:
            method = parts[3]
            status_code = parts[5]
            endpoint = parts[4]

            request_counts[(method),(status_code)] += 1
            endpoint_counts[endpoint]+=1


total_requests = sum(request_counts.values())
print(f"Total API Requests: {total_requests}\n")
print("Counts per endpoint:")
for endpoint, count in endpoint_counts.items():
    print(f"{endpoint}: {count}")





