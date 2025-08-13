# Create the two sets of guest lists
set1 = {'A', 'B', 'C', 'D', 'E'}
set2 = {'B', 'D', 'V', 'X', 'Y', 'Z'}

# Find union of two sets (all unique guests)
union = set1.union(set2)

# Convert set into list to display guests
total_guests = list(union)

# Print results
print("Total guests to be invited in party are:", len(total_guests))
print("Guest List:", total_guests)
