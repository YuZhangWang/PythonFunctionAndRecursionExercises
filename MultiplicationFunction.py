# @author: YuZhangWang
# @date: 2022-02-13 17:31:47
# @link: https://yuzhang.wang/

# P151 5.4
def Mymulti(*SecondValue):
    FirstValue = 1
    for Index in SecondValue:
        FirstValue *= Index
    return FirstValue


print(Mymulti(1, 2, 3, 4, 5))
