# @author: YuZhangWang
# @date: 2022-02-13 17:31:47
# @link: https://yuzhang.wang/

# P151 5.1
def TianZige(Height, L):
    # d是两个空格
    FirstValue, SecondValue, ThirdValue, FourthValue = "+", "--", "|", "  "
    Hang = 7 * SecondValue + FirstValue
    Ch = 7 * FourthValue + ThirdValue
    for _Index in range(Height):
        print(FirstValue + Hang * L)
        print(ThirdValue + Ch * L)
        print(ThirdValue + Ch * L)
        print(ThirdValue + Ch * L)
        print(ThirdValue + Ch * L)
    print(FirstValue + Hang * L)


Height, L = eval(input("请输入行和列(用逗号隔开):"))
TianZige(Height, L)
