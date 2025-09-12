def gcd(a,b):
	if b==0:
		return a
	else:
		return gcd(b,a%b)
a=int(input("enter thr first number"))
b=int(input("ente the second number"))
print("gcd=",gcd(a,b))
