def calculate_stats(input_str):
    try:
        nums = [float(x.strip()) for x in input_str.split(',')]
    except ValueError:
        print("Input harus berupa angka.")
        return None
    if not nums:
        print("Tidak ada angka yang dimasukkan.")
        return None
    total = sum(nums)
    count = len(nums)
    mean = total / count
    max_val = max(nums)
    min_val = min(nums)
    even = sum(1 for x in nums if x % 2 == 0)
    odd = count - even
    return {
        'total': total,
        'count': count,
        'mean': mean,
        'max': max_val,
        'min': min_val,
        'even': even,
        'odd': odd
    }

input_str = input("Masukkan deretan angka yang dipisahkan dengan koma: ").strip()
result = calculate_stats(input_str)
if result:
    mean, maxv, minv, count, even, oddd = result['mean'], result['max'], result['min'], result['count'], result['even'], result['odd']
    print(f"Rata-rata: {mean}")
    print(f"Nilai Maksimum: {maxv}")
    print(f"Nilai Minimum: {minv}")
    print(f"Jumlah Angka: {count}")
    print(f"Jumlah Angka Genap: {even}")
    print(f"Jumlah Angka Ganjil: {oddd}")