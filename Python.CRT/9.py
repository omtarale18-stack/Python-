def func(value, values):
    var=1
    values[0] = 44
t = 3
v = [1,2,3]
func(t, v) # when executed, only address of v is passed to the function, so the value of v[0] will be changed to 44
print(t, v[0])