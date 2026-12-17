completed = 0
pending = 0
cancelled = 0

if status == "completed":
   completd += 1

elif status == "pending":
     pending += 1

else:
    cancelled +=1

print("completed:", completed)
print("pending:",pending)
print("cancelled:", cancelled)



