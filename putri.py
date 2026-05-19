# # selection short
# def selection_sort(arr):
#     for i in range(len(arr)):
#         min_indeks = i # bukan 1
#         for j in range(i+1, len(arr)):
#             if arr[j] < arr[min_indeks]:
#                 min_indeks = j
#         # tukar posisi
#         arr[i], arr[min_indeks] = arr[min_indeks], arr[i]
#     return arr

# data = [5, 3, 2, 4]
# hasil = selection_sort(data)
# print("Hasil sorting:", hasil)


# quick sort 
# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr
    
#     pivot = arr[0] # pilih pivot, biasanya elemen pertama
#     left = []
#     middle = []
#     right = []
    
#     for x in arr:
#         if x < pivot:
#             left.append(x)
#         elif x > pivot:
#             right.append(x) # ini harusnya right, bukan left
#         else:
#             middle.append(x) # indentasi dibenerin
    
#     return quick_sort(left) + middle + quick_sort(right)

# data = [10, 7, 8, 9]
# hasil = quick_sort(data)
# print("Hasil sorting:", hasil)

# #merge short
# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr
    
#     # 1. Bagi array jadi 2 bagian
#     mid = len(arr) // 2
#     left = arr[:mid]
#     right = arr[mid:]
    
#     # 2. Rekursif sorting kedua bagian
#     left = merge_sort(left)
#     right = merge_sort(right)
    
#     # 3. Gabungkan hasil
#     return merge(left, right)


# def merge(left, right):
#     result = []
#     i = j = 0
    
#     # Bandingkan elemen kiri dan kanan
#     while i < len(left) and j < len(right):
#         if left[i] < right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1
    
#     # Tambahkan sisa elemen
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result


# data = [8, 4, 2, 6]
# hasil = merge_sort(data)
# print("Hasil sorting:", hasil)


# #buble short 
# def bubble_sort(arr):
    
#     n = len(arr)
    
#     for i in range(n):
        
#         for j in range(n-i-1):
            
#             if arr[j] > arr[j+1]:
                
#                 arr[j], arr[j+1] = arr[j+1], arr[j]
                
#     return arr

# #data yg mau di urutkan
# data = [5,3,8,1,2]

# #panggil fungsi
# hasil = bubble_sort(data)

# #tampilkan hasil
# print("Data sebelum sorting:",[5,3,8,1,2])
# print("Data setelah sorting:",hasil)


# # STUDI KASUS 1
# nilai_mahasiswa = [80, 90, 75, 85, 90]
# cari_nilai = 87

# if cari_nilai in nilai_mahasiswa:
#     print(f"Nilai {cari_nilai} ditemukan!")
# else:
#     print(f"Nilai {cari_nilai} tidak ada.")

# #studi kasus 2
# nilai_mahasiswa = [80, 90, 75, 85, 90]

# # Urut naik
# nilai_urut_naik = sorted(nilai_mahasiswa)
# print("Urut naik:", nilai_urut_naik)

# # Urut turun
# nilai_urut_turun = sorted(nilai_mahasiswa, reverse=True)
# # print("Urut turun:", nilai_urut_turun)

#  #STUDI KASUS 3
# dokumen = "Algoritma adalah langkah-langkah logis untuk menyelesaikan masalah"
# kata_cari = "Algoritma"

# if kata_cari.lower() in dokumen.lower():
#     print(f"Kata '{kata_cari}' ditemukan dalam dokumen.")
#     print(f"Jumlah kemunculan: {dokumen.lower().count(kata_cari.lower())}")
# else:
#     print(f"Kata '{kata_cari}' tidak ditemukan.")

# #LATIHAN 1
# arr = [4, 7, 1, 9]
# target = 9

# def linear_search(arr, target):
#     for i in range(len(arr)):
#         if arr[i] == target:
#             return i # return index jika ketemu
#     return -1 # return -1 jika tidak ketemu

# hasil = linear_search(arr, target)
# print(f"Angka {target} ditemukan di index {hasil}")

# #latihan 2
# arr = [2, 4, 6, 8, 10]
# target = 10

# def binary_search(arr, target):
#     low = 0
#     high = len(arr) - 1
    
#     while low <= high:
#         mid = (low + high) // 2
#         if arr[mid] == target:
#             return mid
#         elif arr[mid] < target:
#             low = mid + 1
#         else:
#             high = mid - 1
#     return -1

# hasil = binary_search(arr, target)
# print(f"Angka {target} ditemukan di index {hasil}")

#LATIHAN 3
arr = [15, 6, 11, 1]

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j] # tukar posisi
    return arr

hasil = bubble_sort(arr)
print("Hasil sorting:", hasil)