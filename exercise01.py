# 張詠鈞的python工作區
# File: excercise01
# Created: 2025/12/15 下午 06:16
'''基本的猜數字
STEP1:亂數模組引用還有宣告
STEP2:要創造一個讓使用者可以重猜測的環境，因為次數並不是有範圍的while迴圈會比好做
STEP3:基本的數字大小判斷。答對必須要跳出(break)
STEP4:開新局的寫法(判斷Y/N)
STEP5:添加猜測答案的次數
'''
import random

def game_guess():
    guess_ans=random.randint(0,99)
    cnt=0
    while True:
        guess = input("猜數字遊戲開始:請輸入0-99:\n")
        if guess.isdigit():
            cnt += 1
            n=int(guess)
            if n < guess_ans:
                print(f"比{guess}還大")
            elif n > guess_ans:
                print(f"{guess}還小")
            else:
                print(f"猜對了!!你總共花了{cnt}次")
                break
        else:
            print("你輸入的不是數字，請重新輸入")
if __name__ == '__main__':
    while True:
        game_guess()
        rep=input('是否要再來新的一局呢?(Y/N)')
        if rep.lower()!='y':
            break