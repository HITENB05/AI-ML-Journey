s = "python is the most amazing and easy coding language"

freq = {}
for c in s:
    if c != " ":
      if c not in freq:
        freq[c] = 1
      else:
        freq[c] += 1
print(freq)


for k,v in freq.items():
   print(k,v)
mx_v = 0
for k,v in freq.items():
   if v > mx_v:
      mx_v = v
      mx_key = k
print(mx_key)