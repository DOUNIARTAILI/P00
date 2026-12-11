# print(filter.__doc__)

# numbers = [0, 1, 2, 3, 4, 5]

# result = filter(lambda x: x % 2 == 0, numbers)

# print(list(result))

def ft_filter(function, iterable):
    """
    filter(function or None, iterable) --> filter object

    Return an iterator yielding those items of iterable for which function(item)
    is true. If function is None, return the items that are true.
    """
    for item in iterable:
        if function is None:
            if item:
                yield item
        else:
            if function(item):
                yield item



# list method, set method, dictionary assignment, tuple concatenation
# ft_list = ["Hello"]
# ft_tuple = ("Hello", "toto!")
# ft_set = {"Hello", "Hello", "tutu!"}
# ft_dict = {"Hello" : "titi!"}

# Expected output 
# ['Hello', 'World!']
# ('Hello', 'France!')
# {'Hello', 'Paris!'}
# {'Hello': '42Paris!'}

# list method
# input :
ft_list = ["Hello"]
# Expected output : ['Hello', 'World!']
ft_list.append('World!')
print(ft_list)


# tuple method
# input :
ft_tuple = ("Hello", "toto!")
# Expected output : ('Hello', 'France!')
tem_list = (ft_tuple[0],)
tem_list.append('France!')
ft_tuple = tem_list
print(ft_tuple)
# print(tem_list)