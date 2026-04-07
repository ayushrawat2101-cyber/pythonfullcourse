marks = {
    "harry":100,
    "shubham ":20,
    "ayush ":56,
    0:"harry"
}
print(marks,type(marks))
#print(marks["ayush"])
print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"harry":99, "renuka":100})
print(marks)
print(marks.get("harry2")) #print value none 
#print(marks["harry2"]) returns an error 
#print(marks.clear())
#print(marks)
marks2 = marks.copy()
print(marks2)
print(marks2.popitem())
print(marks2)
