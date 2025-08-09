my_dict={'name':'Jack','age':26,'hobby':"reading"}
print("Name :",my_dict.get('name'))
print("name :",my_dict['name'])

my_dict['age'] = 27
print(my_dict)
my_dict['address']='Downtown'
print(my_dict)
my_dict.pop('age')
print(my_dict)
print(my_dict.popitem())
my_dict.clear()
print(my_dict)