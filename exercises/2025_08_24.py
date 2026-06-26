#最安値のお店
a = input().split()
n_super = int(a[0])
n_want = int(a[1])

min = [10000] * n_want
should = [[] for _ in range(n_want)]
count = 0

# スーパーの数繰り返す
for i in range(n_super):
    veg = input().split()
    #買いたい種類数繰り返す
    for j in range(n_want):
        price = int(veg[j])

        #安い方を記録
        if price < min[j]:
            min[j] = price
            should[j] = [i + 1]

        #同額のときの処理
        elif price == min[j]:
            should[j].append(i + 1)


covered = [False] * n_want  # カバー済み野菜
used = set()                # 使用する店
count = 0

while not all(covered):
    best_shop = -1
    best_cover = -1

    # 各店について、どれだけカバーできるか数える
    for shop in range(1, n_super + 1):
        cover_count = 0

        for veg_i in range(n_want):
            if not covered[veg_i] and shop in should[veg_i]:
                cover_count += 1

        if cover_count > best_cover:
            best_cover = cover_count
            best_shop = shop

    # 店を選ぶ
    used.add(best_shop)
    count += 1

    # その店でカバーできる野菜を更新
    for veg_i in range(n_want):
        if best_shop in should[veg_i]:
            covered[veg_i] = True

print(count)