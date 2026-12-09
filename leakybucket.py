
bucket_size = int(input("Enter bucket capacity: "))
output_rate = int(input("Enter output rate: "))
n = int(input("Enter number of packets: "))
a = list(map(int, input("Enter packet sizes: ").split()))
storage = 0
results = []
for i in range(n):
    packet = a[i]
    if packet <= bucket_size - storage:
        storage += packet
        accepted = packet
    else:
        accepted = "Dropped"
    sent = min(storage, output_rate)
    storage -= sent
    results.append([i + 1, packet, accepted, sent, storage])
print("\n{:<10} {:<15} {:<15} {:<10} {:<10}".format(
    "i", "Packet Size", "Accepted", "Sent", "Remaining"
))
print("-" * 60)
for row in results:
    print("{:<10} {:<15} {:<15} {:<10} {:<10}".format(
        row[0], row[1], row[2], row[3], row[4]
    ))
print("\nTransmission completed")
