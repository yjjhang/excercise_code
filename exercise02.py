def my_sum(*nums):
    total = 0
    for n in nums:
        total += n
    return total

def my_minus(*nums):
    total = nums[0]
    for n in nums[1:]:
        total -= n
    return total

def my_mul(*nums):
    total = 1
    for n in nums:
        total *= n
    return total

def my_div(*nums):
    total = nums[0]
    for n in nums[1:]:
        if n == 0:
            print("分母不能為零")
            return None
        total /= n
    return total


if __name__ == "__main__":
    symbol = input("運算(+ - * /)：")

    parts = input("輸入數字(空白分隔)：").split()
    nums = []
    for s in parts:
        nums.append(int(s))

    if symbol == "+":
        r = my_sum(*nums)
    elif symbol == "-":
        r = my_minus(*nums)
    elif symbol == "*":
        r = my_mul(*nums)
    elif symbol == "/":
        r = my_div(*nums)
    else:
        print("運算符號錯誤")
        r = None

    print(r)
