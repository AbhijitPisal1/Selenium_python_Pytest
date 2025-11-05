import json

courses = '{"name" : "Marcus","languages": ["Python","Java"]}'

# The json.loads() method parses a JSON string and returns it as a Python dictionary object.

dict_courses = json.loads(courses)

print(type(dict_courses))
print(dict_courses)
print(f"access java lang {dict_courses['languages'][1]}")


# ******** OPEN AN EXTERNAL JSON FILE AND PARSE ITS CONTENT ******** #
# The json.load() method reads JSON data directly from a file object
# and converts it into a Python dictionary (unlike json.loads(), which parses a JSON string).

with open("course.json") as f:
    data = json.load(f)     # json.load() -- used to read and load content of json file. return content as dictionary object
    print(data)
    print(type(data))

# *** Step-by-step workflow to grab website value from dashboard item: *** #
    # 1. Access the 'dashboard' dictionary from the main 'data' object
    # 2. Retrieve the value associated with the 'website' key

website1 = data['dashboard']['website']
print(website1)


# *** Step-by-step workflow to grab title of second course: *** #
    # 1. Access the 'courses' list from the main 'data' dictionary --> data['courses']
    # 2. Select the second course (index 1) from the list --> data['courses'][1]
    # 3. Retrieve the value of the 'title' key from that course dictionary --> data['courses'][1]['title']

title1 = data['courses'][1]['title']
print(title1)

# *** Step-by-step workflow for grabbing the price of a course without using indexing ***#
    # 1. Access the 'courses' list from the main 'data' dictionary
    # 2. Loop through each course dictionary in the list
    # 3. Check if the 'title' of the current course is 'cypress'
    # 4. If a match is found, print the value of its 'price' key

courses_list = data['courses']
for course in courses_list:
    if course['title'].lower() == "cypress":  # using .lower() makes it case-insensitive (optional)
        print(course['price'])
        assert course['price'] == 40



# ******** COMPARE TWO JSON FILES ******** #
# json.load() is used again here to parse each file into a dictionary.
# Note: Even if two JSON files have the same content, differing element order in lists can make the dicts unequal.

with open("course.json") as file1:
    dict1 = json.load(file1)
    print(dict1)

with open("course1.json") as file2:
    dict2 = json.load(file2)
    print(dict2)

# assert dict1 == dict2
assert dict1 != dict2        # Dicts will not match if list elements differ in order, even if content is the same.


# Use Case:
# json.loads() → Use when you already have a JSON string in memory (e.g., from an API response or variable).
# json.load()  → Use when reading JSON data directly from an external file (commonly larger datasets).
