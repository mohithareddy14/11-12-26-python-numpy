
import numpy as np

# Q1. Create 0-D, 1-D, 2-D and 3-D arrays
arr0 = np.array(10)
arr1 = np.array([10, 20, 30, 40])
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
arr3 = np.array([[[1, 2], [3, 4]],
                 [[5, 6], [7, 8]]])

for arr in [arr0, arr1, arr2, arr3]:
    print("Array:\n", arr)
    print("Dimensions:", arr.ndim)
    print("Shape:", arr.shape)
    print("Size:", arr.size)
    print()


# Q2. Using arange()
a = np.arange(1, 101, 5)
print("Q2:", a)


# Q3. Using linspace()
a = np.linspace(1, 50, 10)
print("Q3:", a)


# Q4. Initialized arrays
zeros = np.zeros((3, 3))
ones = np.ones((4, 4))
full = np.full((2, 3), 100)

print("Q4 - Zeros:\n", zeros)
print("Ones:\n", ones)
print("Full:\n", full)


# Q5. Random integers and statistics
a = np.random.randint(1, 101, 20)

print("Q5 Array:", a)
print("Maximum:", np.max(a))
print("Minimum:", np.min(a))
print("Average:", np.mean(a))
print("Sum:", np.sum(a))


# Q6. Logarithmically spaced values
a = np.logspace(1, 5, 5)
print("Q6:", a)


# Q7. Data type conversion
a = np.array([10.5, 20.8, 30.9, 40.2])

arr_int = a.astype(int)
arr_float32 = a.astype(np.float32)
arr_float64 = a.astype(np.float64)

print("Q7 Integer:", arr_int, arr_int.dtype)
print("Float32:", arr_float32, arr_float32.dtype)
print("Float64:", arr_float64, arr_float64.dtype)


# Q8. 5x5 array properties
a = np.arange(1, 26).reshape(5, 5)

print("Q8 Array:\n", a)
print("Shape:", a.shape)
print("Size:", a.size)
print("Dimensions:", a.ndim)
print("Data type:", a.dtype)
print("Item size:", a.itemsize)


# Q9. Memory consumption
a = np.arange(100, dtype=np.int64)

memory = a.size * a.itemsize

print("Q9 Size:", a.size)
print("Item size:", a.itemsize)
print("Total memory:", memory, "bytes")


# Q10. Positive and negative indexing
a = np.arange(10, 101)

print("Q10 First:", a[0])
print("Last:", a[-1])
print("Third:", a[2])
print("Second Last:", a[-2])


# Q11. 2-D Array Indexing
a = np.array([[10, 20, 30],
              [40, 50, 60],
              [70, 80, 90]])

print("Q11 10:", a[0, 0])
print("50:", a[1, 1])
print("90:", a[2, 2])
print("30:", a[0, 2])
print("70:", a[2, 0])


# Q12. Slicing and reversing
a = np.arange(1, 21)

print("Q12 First five:", a[:5])
print("Last five:", a[-5:])
print("Every second:", a[::2])
print("Reversed:", a[::-1])


# Q13. 5x5 Matrix Slicing
a = np.arange(1, 26).reshape(5, 5)

sub = a[1:4, 1:4]

print("Q13 Original Matrix:\n", a)
print("Sub Matrix:\n", sub)


# Q14. 3-D Array
a = np.arange(1, 25).reshape(2, 3, 4)

print("Q14 First Matrix:\n", a[0])
print("Second Matrix:\n", a[1])
print("Last two columns:\n", a[:, :, -2:])


# Q15. Fancy Indexing
a = np.array([10, 20, 30, 40, 50, 60, 70, 80])

result = a[[1, 3, 5, 7]]

print("Q15:", result)


# Q16. Boolean Masking
a = np.random.randint(1, 101, 20)

print("Q16 Array:", a)
print("Values > 50:", a[a > 50])
print("Values < 25:", a[a < 25])
print("Values between 30 and 70:",
      a[(a >= 30) & (a <= 70)])


# Q17. Student Marks
marks = np.array([45, 78, 90, 32, 88,
                  56, 95, 25, 67, 85])

print("Q17 Marks > 60:", marks[marks > 60])
print("Marks < 35:", marks[marks < 35])
print("Count >= 60:", np.sum(marks >= 60))

modified = marks.copy()
modified[modified < 35] = 0

print("Modified Marks:", modified)
print("Average:", np.mean(modified))


# Q18. Iteration using nditer()
a = np.array([[10, 20, 30],
              [40, 60, 70],
              [80, 90, 100]])

total = 0
even_count = 0
greater_50 = []

print("Q18 Elements:")

for x in np.nditer(a):
    print(x)
    total += int(x)

    if x % 2 == 0:
        even_count += 1

    if x > 50:
        greater_50.append(int(x))

print("Total Sum:", total)
print("Even Count:", even_count)
print("Values > 50:", greater_50)


# Q19. Iteration using ndenumerate()
print("Q19 Diagonal Elements:")

for index, value in np.ndenumerate(a):
    if index[0] == index[1]:
        print("Index:", index, "Value:", value)


# Q20. Sales Data Analysis
sales = np.array([1000, 2500, 500, 4000,
                  1500, 5000, 3000, 800])

print("Q20 Total Sales:", np.sum(sales))
print("Maximum Sales:", np.max(sales))
print("Minimum Sales:", np.min(sales))
print("Sales > 2000:", sales[sales > 2000])

modified_sales = sales.copy()
modified_sales[modified_sales < 1000] = 1000

print("Modified Sales:", modified_sales)
print("Average Sales:", np.mean(modified_sales))


# Q21. Employee Salary Analysis
salary = np.array([25000, 35000, 45000, 20000,
                   60000, 55000, 30000, 75000])

print("Q21 Highest Salary:", np.max(salary))
print("Lowest Salary:", np.min(salary))
print("Salaries > 40000:", salary[salary > 40000])

increased_salary = salary * 1.10

print("Salary after 10% Increase:", increased_salary)
print("Count > 50000:",
      np.sum(increased_salary > 50000))
print("Average Salary:", np.mean(increased_salary))
