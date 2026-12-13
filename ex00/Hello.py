ft_list = ["Hello"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "Hello", "tutu!"}
ft_dict = {"Hello" : "titi!"}

ft_list.append("World!")

tuple_list = list(ft_tuple)
tuple_list.pop()
ft_tuple = tuple(tuple_list) + ("Morroco!",)

ft_set.remove("tutu!")
ft_set.add("Khouribga!")

ft_dict["Hello"] = "1337Khouribga!"

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
