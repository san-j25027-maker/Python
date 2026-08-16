#                                   引数が渡されなかった場合は１
def total_price_1item(unit_price, quantity=1):
    total_price = unit_price * quantity
    return total_price

total_price = total_price_1item(120)
print(total_price)


def total_price_1item(unit_price, quantity=1):
    total_price = unit_price * quantity
    return total_price
#引数を渡したときはその通りに
total_price = total_price_1item(quantity=20, unit_price=130)
print(total_price)

#タイプアノテーション
#二つともint型を設定
def total_price_1item(unit_price:int, quantity:int) -> int:
    total_price = unit_price * quantity
    return total_price

total_price = total_price_1item(quantity=130, unit_price=3)
print(total_price)
#'1'は文字列で扱われてしまう
total_price = total_price_1item(quantity=130, unit_price='1')
print(total_price)

#初期値も設定  fフォーマットなのでstr型を返す
def total_price_1item(unit_price:int, quantity:int=1) -> str:
    total_price = unit_price * quantity
    return f'\{total_price:,}'

total_price = total_price_1item(unit_price=1300)
print(total_price)