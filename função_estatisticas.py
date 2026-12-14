#função em python

def estatistica(nums):
    total = sum(nums)
    media = total / len(nums)
    return total, media

t,m = estatistica([8,9,7])
print(f'Total: {t}, Média: {m}')

t1, m1 = estatistica([1])
print(f"Total: {t1}, Média: {m1}")