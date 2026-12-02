# Data Wrangler - Analytics Tool
# Data Structures Mini-Project

# ---------------- 1. STRINGS ----------------
raw_data = """
  alice , bob@email.com , 24
Bob ,  , 30
 CHARLIE, charlie@email.com, 24
  david smith, david@spam.com, 31
alice , bob@email.com , 24
 eva green ,eva@mail.org, 22
FRANK , frank@fake.net , 27
"""

print("=" * 50)
print("SECTION 1: STRING CLEANING")
print("=" * 50)

records = []   # list of (name, email, age)
for line in raw_data.strip().split("\n"):
    parts = line.split(",")
    name = parts[0].strip().title()
    email = parts[1].strip().lower()
    age = int(parts[2].strip())
    records.append((name, email, age))
    print(f"Cleaned: {name!r} | {email!r} | {age}")

# ---------------- 2. LISTS ----------------
print("\n" + "=" * 50)
print("SECTION 2: LIST PROCESSING")
print("=" * 50)

names = [r[0] for r in records]
print("All names:", names)

# remove duplicates but keep order
unique_names = []
for n in names:
    if n not in unique_names:
        unique_names.append(n)      # append()
print("Unique names:", unique_names)

# list comprehension - only users with a valid email
valid_users = [r[0] for r in records if "@" in r[1] and "." in r[1]]
print("Users with valid email:", valid_users)

unique_names.sort()                 # sort()
print("Sorted names:", unique_names)

unique_names.remove("Frank")        # remove()
print("After removing Frank:", unique_names)

# ---------------- 3. TUPLES ----------------
print("\n" + "=" * 50)
print("SECTION 3: TUPLES")
print("=" * 50)

CONFIG = (100, "Guest", "v1.2")
max_users, default_role, version = CONFIG   # unpacking
print("Max users:", max_users)
print("Default role:", default_role)
print("Version:", version)

ages_tuple = tuple(r[2] for r in records)
print("Ages tuple:", ages_tuple)
print("Times age 24 appears:", ages_tuple.count(24))
print("First index of age 31:", ages_tuple.index(31))

# ---------------- 4. SETS ----------------
print("\n" + "=" * 50)
print("SECTION 4: SETS")
print("=" * 50)

domains = {r[1].split("@")[1] for r in records if "@" in r[1]}
print("Unique domains:", domains)

banned_domains = {"spam.com", "fake.net"}
print("Banned domains:", banned_domains)

print("Domains that are banned (intersection):", domains.intersection(banned_domains))
print("Safe domains (difference):", domains.difference(banned_domains))

banned_users = [r[0] for r in records if "@" in r[1] and r[1].split("@")[1] in banned_domains]
print("Users with banned domains:", banned_users)

# ---------------- 5. DICTIONARIES ----------------
print("\n" + "=" * 50)
print("SECTION 5: DICTIONARIES")
print("=" * 50)

age_dict = {}
for name, email, age in records:
    age_dict[name] = age            # duplicates get overwritten
print("Name -> Age:", age_dict)

over_25 = {name: age > 25 for name, age in age_dict.items()}
print("Over 25?:", over_25)

print("\nFinal Summary")
print("-" * 30)
for name, flag in over_25.items():
    status = "Over 25" if flag else "25 or under"
    print(f"{name:<12} age {age_dict[name]:<3} -> {status}")

print("\nTotal raw records:", len(records))
print("Unique users:", len(age_dict))
print("Average age:", round(sum(age_dict.values()) / len(age_dict), 1))
