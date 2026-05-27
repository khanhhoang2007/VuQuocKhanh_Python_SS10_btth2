# 1. Phân tích và thiết kế giải pháp
# Phân tích Input / Output
# Input

# Người dùng nhập:

# Dữ liệu	Kiểu dữ liệu
# Lựa chọn menu	int
# Tên bài hát	string
# Vị trí chèn/xóa	int

# Danh sách phát nhạc:

# playlist = []
# Output

# Chương trình hiển thị:

# Danh sách bài hát
# Thông báo thêm/xóa thành công
# Kết quả sắp xếp
# 3 bài hát đầu tiên
# Các thông báo lỗi nếu dữ liệu không hợp lệ
# Đề xuất giải pháp
# Các phương thức List sử dụng
# Phương thức	Công dụng
# append()	Thêm cuối danh sách
# insert()	Chèn theo vị trí
# remove()	Xóa theo tên
# pop()	Xóa theo vị trí
# sort()	Sắp xếp
# len()	Lấy số lượng phần tử
# Giải pháp xử lý
# Chức năng thêm bài hát
# Thêm cuối:
# playlist.append(song_name)
# Chèn theo vị trí:
# playlist.insert(index, song_name)
# Chức năng xem danh sách

# Dùng for + enumerate() để hiển thị STT.

# Chức năng xóa bài hát
# Xóa theo tên:
# playlist.remove(song_name)
# Xóa theo vị trí:
# playlist.pop(index)
# Chức năng sắp xếp/trích xuất
# Sắp xếp:
# playlist.sort()
# Lấy 3 bài đầu:
# playlist[:3]
# Kiểm tra dữ liệu hợp lệ
# Kiểm tra menu
# Chỉ cho nhập số nguyên
# Nếu nhập chữ:
# isdigit()
# Kiểm tra danh sách rỗng

# Nếu:

# len(playlist) == 0

# → Báo:

# "Danh sach phat hien dang trong!"
# Kiểm tra vị trí hợp lệ

# Điều kiện:

# 0 <= index <= len(playlist)
# Thuật toán (Pseudocode)
# Khởi tạo playlist rỗng

# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn

#     Nếu chọn 1:
#         Hiển thị menu thêm
#         Nhập cách thêm

#         Nếu thêm cuối:
#             append()

#         Nếu chèn:
#             nhập index
#             kiểm tra hợp lệ
#             insert()

#     Nếu chọn 2:
#         Nếu danh sách rỗng:
#             báo lỗi
#         Ngược lại:
#             hiển thị playlist

#     Nếu chọn 3:
#         Nếu danh sách rỗng:
#             báo lỗi

#         Hiển thị menu xóa

#         Nếu xóa theo tên:
#             kiểm tra tồn tại
#             remove()

#         Nếu xóa theo vị trí:
#             kiểm tra index
#             pop()

#     Nếu chọn 4:
#         Nếu danh sách rỗng:
#             báo lỗi

#         Hiển thị menu phụ

#         Nếu sắp xếp:
#             sort()

#         Nếu trích xuất:
#             lấy 3 bài đầu

#     Nếu chọn 5:
#         kết thúc chương trình
# =========================
# HE THONG QUAN LY PLAYLIST
# =========================

# Danh sách phát nhạc
playlist = []

# =========================
# Chương trình chính
# =========================
while True:

    print("\n========== MENU ==========")
    print("1. Them bai hat")
    print("2. Xem danh sach phat")
    print("3. Xoa bai hat")
    print("4. Sap xep / Trich xuat")
    print("5. Thoat")

    choice = input("Nhap lua chon: ")

    # Kiểm tra menu hợp lệ
    if not choice.isdigit():
        print("Lua chon khong hop le, vui long nhap so nguyen.")
        continue

    choice = int(choice)

    # =========================
    # Chức năng 1: Thêm bài hát
    # =========================
    if choice == 1:

        print("\n1. Them vao cuoi danh sach")
        print("2. Chen vao vi tri bat ky")

        sub_choice = input("Nhap lua chon: ")

        if not sub_choice.isdigit():
            print("Lua chon khong hop le, vui long nhap so nguyen.")
            continue

        sub_choice = int(sub_choice)

        # Thêm cuối danh sách
        if sub_choice == 1:

            song_name = input("Nhap ten bai hat: ")

            playlist.append(song_name)

            print("Them bai hat thanh cong.")
            print("So luong bai hat hien tai:", len(playlist))

        # Chèn theo vị trí
        elif sub_choice == 2:

            song_name = input("Nhap ten bai hat: ")

            index = input("Nhap vi tri can chen: ")

            if not index.isdigit():
                print("Vi tri khong hop le.")
                continue

            index = int(index)

            # Kiểm tra vị trí hợp lệ
            if index < 0 or index > len(playlist):
                print("Vi tri khong hop le.")
                continue

            playlist.insert(index, song_name)

            print("Chen bai hat thanh cong.")
            print("So luong bai hat hien tai:", len(playlist))

        else:
            print("Lua chon khong hop le.")

    # =========================
    # Chức năng 2: Xem playlist
    # =========================
    elif choice == 2:

        # Kiểm tra danh sách rỗng
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
            continue

        print("\n===== PLAYLIST =====")

        for index, song in enumerate(playlist, start=1):
            print(index, ".", song)

    # =========================
    # Chức năng 3: Xóa bài hát
    # =========================
    elif choice == 3:

        # Kiểm tra danh sách rỗng
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
            continue

        print("\n1. Xoa theo ten bai hat")
        print("2. Xoa theo vi tri")

        delete_choice = input("Nhap lua chon: ")

        if not delete_choice.isdigit():
            print("Lua chon khong hop le, vui long nhap so nguyen.")
            continue

        delete_choice = int(delete_choice)

        # Xóa theo tên
        if delete_choice == 1:

            song_name = input("Nhap ten bai hat can xoa: ")

            # Kiểm tra tồn tại
            if song_name in playlist:

                playlist.remove(song_name)

                print("Da xoa bai hat", song_name, "khoi danh sach.")

            else:
                print("Khong tim thay bai hat trong danh sach phat.")

        # Xóa theo vị trí
        elif delete_choice == 2:

            index = input("Nhap vi tri can xoa: ")

            if not index.isdigit():
                print("Vi tri khong hop le.")
                continue

            index = int(index)

            # Kiểm tra vị trí hợp lệ
            if index < 0 or index >= len(playlist):
                print("Vi tri khong hop le.")
                continue

            deleted_song = playlist.pop(index)

            print("Da xoa bai hat", deleted_song, "khoi danh sach.")

        else:
            print("Lua chon khong hop le.")

    # =========================
    # Chức năng 4: Sắp xếp
    # =========================
    elif choice == 4:

        # Kiểm tra danh sách rỗng
        if len(playlist) == 0:
            print("Danh sach phat hien dang trong!")
            continue

        print("\n1. Sap xep A-Z")
        print("2. Nghe thu 3 bai hat dau")

        sort_choice = input("Nhap lua chon: ")

        if not sort_choice.isdigit():
            print("Lua chon khong hop le, vui long nhap so nguyen.")
            continue

        sort_choice = int(sort_choice)

        # Sắp xếp playlist
        if sort_choice == 1:

            playlist.sort()

            print("Danh sach sau khi sap xep:")

            for index, song in enumerate(playlist, start=1):
                print(index, ".", song)

        # Trích xuất 3 bài đầu
        elif sort_choice == 2:

            print("3 bai hat dau tien:")

            first_three = playlist[:3]

            for index, song in enumerate(first_three, start=1):
                print(index, ".", song)

        else:
            print("Lua chon khong hop le.")

    # =========================
    # Chức năng 5: Thoát
    # =========================
    elif choice == 5:

        print("Cam on ban da su dung dich vu. Tam biet!")

        break

    # =========================
    # Menu không hợp lệ
    # =========================
    else:

        print("Lua chon khong hop le.")