#Exercise 3

my_list = [2,2,3,4,5,6,7,25]
my_templist = my_list[0]
my_list[0]=my_list[-1]
my_list[-1]=my_templist
print(my_list)