import pytest

my_list = [1, 3, 5, 7, 9]

def contains_five(my_list):
    #my_list = [1,2,3,4,5]
    return my_list

def test_contains_five():
    if len(contains_five(my_list))== 5:
        assert True

my_new_dict = {'a' : 1}

my_new_dict['b']= 2

print(my_new_dict)