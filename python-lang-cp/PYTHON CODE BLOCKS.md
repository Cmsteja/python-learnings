

1. Prefix = [0, *accumulate(arr)]
    
2. gcd = math.gcd(*nums) where nums is an array and the * is to convert list into elements
    

3. Logic for gcd ⇒ gcd(a,b) = gcd(b,a%b) 
    

```
		def gcd(a,b):
		
			while b!=0:
			
				a,b = b,a%b
			
			return a
		
		def lcm(a,b):
		
			return (a//gcd(a,b))*b --> simple logic a*b = lcm(a,b)*gcd(a,b)
```

  

3. Lcm = math.lcm(*nums) where nums is an array and the * is to convert list into elements
4. IMPORTANT BITWISE OPERATIONS
	1. To get the righmost 1, do (n & (n - 1) )^n