import json
name = input("Enter you name: ")
age = int(input("Enter your age here: "))
gender = input("Enter your gender: ")
major=input("Enter you major in college: ")

data_dictionary = {
    "name": name, "age": age, "gender":gender, "major": major
}
saved_data = open("./phase3/fileReadWrite.json",'w')
json.dump(data_dictionary,saved_data,indent=4)
saved_data.close()

read_data = open("./phase3/fileReadWrite.json", "r")
print(read_data.readlines())
read_data.close()