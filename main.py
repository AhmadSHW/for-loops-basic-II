#1
from ast import arg


def biggie_size(arr):
	for i in range(len(arr)):
		if arr[i] > 0:
			arr[i] = "big"
	return arr

#2
def count_positives(arr):
	count = 0
	for i in range(len(arr)):
		if arr[i] > 0:
			count += 1
	arr[len(arr)-1] = count
	return arr

#3
def sum_total(arr):
	sum = 0
	for i in range(len(arr)):
		sum += arr[i]
	return sum

#4
def average(arr):
	sum = 0
	for i in range(len(arr)):
		sum += arr[i]
	return sum/len(arr)

#5
def length(arr):
	count = 0
	for i in range(len(arr)):
		count += 1
	return count

#6
def minimum(arr):
	if len(arr) == 0:
		return False
	min = arr[0]
	for i in range(len(arr)):
		if arr[i] < min:
			min = arr[i]
	return min

#7
def maximum(arr):
	if len(arr) == 0:
		return False
	max = arr[0]
	for i in range(len(arr)):
		if arr[i] > max:
			max = arr[i]
	return max

#8
def ultimate_analysis(arr):
	if len(arr) == 0:
		return False
	sum = 0
	min = arr[0]
	max = arr[0]
	for i in range(len(arr)):
		sum += arr[i]
		if arr[i] < min:
			min = arr[i]
		if arr[i] > max:
			max = arr[i]
	return {"sumTotal": sum, "average": sum/len(arr), "minimum": min, "maximum": max, "length": len(arr)}
#or
def ultimate_analysis(arr):	
	if not arr:
		return {}
	total = sum(arr)
	return {"sumTotal": total, "average": total/len(arr), "minimum": min(arr), "maximum": max(arr), "length": len(arr)}




# #9
# def reverse_list(arr):
# 	for i in range(len(arr)//2):
# 		temp = arr[i]
# 		arr[i] = arr[len(arr)-1-i]
# 		arr[len(arr)-1-i] = temp
# 	return arr

# #or

# arr[i], arr[len(arr)-1-i] = arr[len(arr)-1-i], arr[i]
