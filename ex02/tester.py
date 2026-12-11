from find_ft_type import all_thing_is_obj
ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}
all_thing_is_obj(ft_list)
all_thing_is_obj(ft_tuple)
all_thing_is_obj(ft_set)
all_thing_is_obj(ft_dict)
all_thing_is_obj("Brian")
all_thing_is_obj("Toto")
print(all_thing_is_obj(10))


print("test 1", isinstance(["Hello"], list))
print("test 2", isinstance(("Hello"), str))
print("test 3", isinstance(("Hello",), list))
print("test 4", type(("Hello",)))


# The main difference is:
# - type(object) tells you the exact type of an object.
# - isinstance(object, list) checks whether an object belongs to a specific type or its subclasses. It returns True or False.


# 3. The important difference: inheritance
# This is where isinstance() becomes more powerful.
# class MyList(list):
#     pass

# my_object = MyList()

# print(type(my_object))
# print(isinstance(my_object, list))
# Why?
# - type(my_object) returns MyList, its exact class.
# - isinstance(my_object, list) returns True because MyList inherits from list.


# Why I recommend isinstance():?

# Because:
# - isinstance() checks the object's category.
# - type() displays its exact class.
# Remember: type() identifies. isinstance() verifies.