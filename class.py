my_list=[1,2,3]
#                                                  APPEND
"""my_list.append(4)
print(my_list)"""

#                                                  EXTEND
"""my_list.extend([4,5,6])
print(my_list)"""
#                                                     +
"""number = [6]
my_list = my_list + number
print (my_list)"""
#                                                    +=
# my_list = my_list + [4,5,6]
"""second_list=[4,5,6]  
   my_list +=second_list
   print(my_list)"""

#                                                    FOR
"""for x in [4,5,6]:
   my_list.append(x)
   print(my_list)"""

#                                                     *
"""second_list=[4,5,6]
my_list += second_list*3
print(my_list)"""

#                                                   INSERT
# my_list.insert(len(my_list),4)
"""my_list.insert(3,4)
print(my_list)"""

#                                                  MODULES
"""import operator
operator.iadd(my_list,[4,5,6])
print(my_list)"""

#                                              ITERTOOLS MODULE
"""from itertools import chain
my_list = list(chain(my_list,[4,5,6]))
print(my_list)"""

#                                                   SLICING
"""my_list=[1,2,3]
x= my_list[:]
print(x)"""

#                                            COPYING WITH SLICING
"""#my_list[len(my_list) : ] =[4,5,6] 
my_list[2:]=[4,5,6]
print(my_list)"""

#                                                    DEQUE
"""from collections import deque
dq= deque([1,2,3])
dq.append(4)
print(dq)

dq.extend([4,5,6])
print(dq)"""

#                                       TO SEPARATE THE "," WE USE UNPACK
#unpack = *
"""print(*my_list)
print(*my_list,sep=' | ')"""

#                                           LIST ADD (INTERNAL METHOD)
"""my_list = my_list.__add__([4])
print (my_list)"""

#