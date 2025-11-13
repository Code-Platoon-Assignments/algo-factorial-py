def factorial(num):
	if num < 0:
		print("No can do.")
	if num == 0 or num == 1:
		return 1
	ans = 1
	while num > 0:
		ans *= num
		num -= 1
	return ans

		
	pass