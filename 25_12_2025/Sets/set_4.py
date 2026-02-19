# set.issubset()
#----------------------
# set1={'a','b','c'}
# set2={'a','c','d'}
# print(set1<=set2)
#----------------------------
set1={1,2,3,4,5}
set2={1,2}
print(set2.issubset(set1))
print(set2<=set1)
#----------------------------
print(set1.issuperset(set2))
print(set1>=set2)
