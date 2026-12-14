class Solution:
    def distMoney(self, money: int, children: int) -> int:
        if money < children:
            return -1

        money -= children  # Give $1 to every child

        eight = min(money // 7, children)

        money -= eight * 7
        children -= eight

        if children == 0:
            if money == 0:
                return eight
            return eight - 1

        if money == 3 and children == 1:
            eight -= 1

        return eight