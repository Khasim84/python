is_even=lambda x:True if x==0 else False if x==1 else is_even(x-2)
check_num=lambda x: "even" if is_even(x)  else "odd"
print(check_num(2))
print(check_num(7))
	 
	
