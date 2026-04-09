# Fungsi Binary Search
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid  # ditemukan
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1  # tidak ditemukan


# Data contoh (huruf harus diurutkan)
data = list("MUH. RIZKY PRAWIRA")

# Urutkan data terlebih dahulu
data_sorted = sorted(data)

print("Data setelah diurutkan:", data_sorted)

# Target yang dicari
target = "A"

# Panggil fungsi binary search
hasil = binary_search(data_sorted, target)

# Output
if hasil != -1:
    print(f"Huruf '{target}' ditemukan di index ke-{hasil}")
else:
    print(f"Huruf '{target}' tidak ditemukan")