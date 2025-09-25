#lists are mutable
# arr = [1,3,2];
# # print(arr[1]);
# # print(arr)
# print(arr[1:len(arr)])


#list methods -> append, sort, reverse, insert
# arr.append(4);
# print(arr.sort())
# print(arr.reverse())
# arr.remove(1)
# arr.pop(1)
# print(arr)


##tuples are immutable;;
# arr = (1,2,3,4,5);
# arr[0] = 20; ##not allowed
# print(arr)

# tup = ();
# tup = (1,) ##not define just by (1) take it as integer
# tup.index(1);
# tup.count(1);
# print(tup)



####questions
# movie1 = (input("enter first movie"));
# movie2 =( input("enter second movie"));
# movie3 = (input("enter second movie"));

# arr = [];
# arr.append(movie1);
# arr.append(movie2);
# arr.append(movie3);
# print(arr);


# arr = [1,2,3,2,1];
# arr2 = arr.copy()
# arr2.reverse();

# if(arr == arr2) :
# 	print("palindrome");
# else :
# 	print("not palindrome");




arr = ["c","a","a"];
print(arr.count("a"));
arr.sort();
print(arr);