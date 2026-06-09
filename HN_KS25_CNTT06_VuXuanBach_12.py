

# hàm hiển thị
def seen(order_list) :
  if not order_list:
    print("Danh sách đơn hàng hiện tại đang trống !!")
    return
  
  print("\n----- DANH SÁCH ĐƠN HÀNG HIỆN TẠI -----")
  for value in order_list :
    print(f"Mã: {value['order_id']:<6} | Tên người nhận: {value['name']:<15} | Giá đơn hàng: {value['gia_don_hang']:<10} VNĐ| Khoảng cách: {value['khoang_cach']:<7} km| Giá vận chuyển: {value['gia_van_chuyen']:<10} VNĐ| Tổng tiền: {value['tong_tien']:<13} VNĐ| Phân loại: {value['phan_loai']}")

# Lấy index của mã đơn hàng 
def index_order_id(order_list , order_id_new) :
  index = next(( index for index , value in enumerate(order_list) if value['order_id'] == order_id_new), -1)
  return index

# hàm tính chi phi vận chuyển 
def tinh_chi_phi(khoang_cach_moi) :
  if khoang_cach_moi >= 50 :
    return 80000 , 'Hỏa tốc liên tỉnh'
  elif khoang_cach_moi >= 15 :
    return 40000 , 'Đường dài'
  elif khoang_cach_moi >= 5 :
    return 25000 , 'Nội vùng'
  else :
    return 15000 , 'Nội thành'

# tiếp nhận đơn hàng mới 
def add_order(order_list) :
  while True :
    order_id_new = input("\nNhập mã đơn hàng mới: ").strip().upper()
    if not order_id_new :
      print("Mã đơn hàng không được để trống !!")
      continue
    
    if index_order_id(order_list , order_id_new) != -1 :
      print("Mã đơn đã tồn tại !!")
      continue
    break
  
  while True :
    name_nguoi_nhan_moi = input("Nhập tên người nhận: ").strip().title()
    if name_nguoi_nhan_moi == "" :
      print("Không được để trống")
      continue
    break
  
  while True :
      gia_tien_hang_moi = input("Nhập giá tiền hàng hóa: ").strip()
      if gia_tien_hang_moi == "" :
        print("Không được để trống")
        continue
      
      try :
        gia_tien_hang_moi = float(gia_tien_hang_moi)
      except ValueError :
        print("Lỗi! Vui lòng nhập số tiền !!")
        continue
      
      if gia_tien_hang_moi < 0 :
        print("Vui lòng nhập lớn hơn hoặc bằng 0")
        continue
      break
    
  while True :
      khoang_cach_moi = input("Nhập khoảng cách: ").strip()
      if khoang_cach_moi == "" :
        print("Không được để trống")
        continue
      
      try :
        khoang_cach_moi = float(khoang_cach_moi)
      except ValueError :
        print("Lỗi! Vui lòng nhập số tiền !!")
        continue
      
      if khoang_cach_moi <= 0 :
        print("Vui lòng nhập lớn hơn 0")
        continue
      break
  
  gia_van_chuyen_moi_def = tinh_chi_phi(khoang_cach_moi)
  gia_van_chuyen_moi = gia_van_chuyen_moi_def[0] 
  tong_tien_moi = gia_van_chuyen_moi_def[0] + gia_tien_hang_moi
  phan_loai_moi = gia_van_chuyen_moi_def[1]
  
  
  don_hang_moi =  {
      'order_id' : order_id_new,
      'name' : name_nguoi_nhan_moi,
      'gia_don_hang' : gia_tien_hang_moi,
      'khoang_cach' : khoang_cach_moi,
      'gia_van_chuyen' : gia_van_chuyen_moi,
      'tong_tien' : tong_tien_moi ,
      'phan_loai' : phan_loai_moi
    }
  order_list.append(don_hang_moi)
  print("Đã thêm đơn hàng mới thành công !!")
  
  
# Cập nhật thông tin giao hàng 
def update_order(order_list) :
  while True :
      order_id_new = input("\nNhập mã đơn hàng mới: ").strip().upper()
      if not order_id_new :
        print("Mã đơn hàng không được để trống !!")
        continue
      break
  index = index_order_id(order_list , order_id_new)
  
  if index == -1 :
    print("Mã đơn không tồn tại !!")
    return
  
  while True :
    name_nguoi_nhan_moi = input("Nhập tên người nhận: ").strip().title()
    if name_nguoi_nhan_moi == "" :
      print("Không được để trống")
      continue
    break
  
  while True :
      gia_tien_hang_moi = input("Nhập giá tiền hàng hóa: ").strip()
      if gia_tien_hang_moi == "" :
        print("Không được để trống")
        continue
      
      try :
        gia_tien_hang_moi = float(gia_tien_hang_moi)
      except ValueError :
        print("Lỗi! Vui lòng nhập số tiền !!")
        continue
      
      if gia_tien_hang_moi < 0 :
        print("Vui lòng nhập lớn hơn hoặc bằng 0")
        continue
      break
    
  while True :
      khoang_cach_moi = input("Nhập khoảng cách: ").strip()
      if khoang_cach_moi == "" :
        print("Không được để trống")
        continue
      
      try :
        khoang_cach_moi = float(khoang_cach_moi)
      except ValueError :
        print("Lỗi! Vui lòng nhập số tiền !!")
        continue
      
      if khoang_cach_moi <= 0 :
        print("Vui lòng nhập lớn hơn 0")
        continue
      break
  
  gia_van_chuyen_moi_def = tinh_chi_phi(khoang_cach_moi)
  gia_van_chuyen_moi = gia_van_chuyen_moi_def[0] 
  tong_tien_moi = gia_van_chuyen_moi_def[0] + gia_tien_hang_moi
  phan_loai_moi = gia_van_chuyen_moi_def[1]
  
  order_list[index]['name'] = name_nguoi_nhan_moi
  order_list[index]['gia_don_hang'] = gia_tien_hang_moi
  order_list[index]['khoang_cach'] = khoang_cach_moi
  order_list[index]['gia_van_chuyen'] = gia_van_chuyen_moi
  order_list[index]['tong_tien'] = tong_tien_moi
  order_list[index]['phan_loai'] = phan_loai_moi
  
  print(f"Đã cập nhật thành công cho đơn hàng {order_id_new}")
  
# Xóa đơn hàng 
def delete_order(order_list) :
  while True :
      order_id_new = input("\nNhập mã đơn hàng cần xóa: ").strip().upper()
      if not order_id_new :
        print("Mã đơn hàng không được để trống !!")
        continue
      break
  index = index_order_id(order_list , order_id_new)
  
  if index == -1 :
    print("Mã đơn không tồn tại !!")
    return
  
  while True :
    xac_nhan = input("Bạn có chắc chắn muốn hủy và xóa đơn hàng này không (Y/N): ").strip().upper()
    if not xac_nhan :
      print("Không được để trống !!")
      continue
    break
  
  if xac_nhan == 'Y' :
    order_list.pop(index) 
    print(f"Đã xóa thành công đơn hàng {order_id_new}")
  else :
    print("Đã hủy thao tác xóa đơn hàng")
    
# Tìm kiếm đơn hàng
def tim_kiem(order_list) :
  while True :
    choice = input("""\n---- PHƯƠNG PHÁP TÍM KIẾM ----
  1. Tìm kiếm chính xác theo mã OD
  2. Tìm kiếm gần đúng theo tên
Nhập lựa chọn của bạn(1-8):_""").strip()
    if not choice :
      print("Không được để trống")
      continue
    try :
      choice = int(choice)
    except ValueError :
      print("Vui lòng chọn số nguyên !!")
      continue
  
    match choice :
      case 1 :
        while True :
              search_id = input("Nhập mã OD cần tìm kiếm: ").strip().upper()
              if not search_id :
                print("Mã đơn hàng không được để trống !!")
                continue
              break
        index = index_order_id(order_list , search_id)
          
        if index == -1 :
            print("Không tìm thấy mã OD !!")
            return
        else :
          print("\n----- DANH SÁCH TÌM ĐƯỢC -----")
          print(f"Mã: {order_list[index]['order_id']:<6} | Tên người nhận: {order_list[index]['name']:<15} | Giá đơn hàng: {order_list[index]['gia_don_hang']:<10} | Khoảng cách: {order_list[index]['khoang_cach']:<7} km| Giá vận chuyển: {order_list[index]['gia_van_chuyen']:<10} VNĐ| Tổng tiền: {order_list[index]['tong_tien']:<13}| Phân loại: {order_list[index]['phan_loai']}")
          
          break
      case 2 :
        while True :
          search_id = input("Nhập tên cần tìm kiếm: ").strip().upper()
          if not search_id :
            print("Mã đơn hàng không được để trống !!")
            continue
          break
          
        check = False
        print("\n----- DANH SÁCH TÌM ĐƯỢC -----")
        for value in order_list :
          if search_id in value['name'].upper() :
            check = True 
            print(f"Mã: {value['order_id']:<6} | Tên người nhận: {value['name']:<15} | Giá đơn hàng: {value['gia_don_hang']:<10} | Khoảng cách: {value['khoang_cach']:<7} km| Giá vận chuyển: {value['gia_van_chuyen']:<10} VNĐ| Tổng tiền: {value['tong_tien']:<13}| Phân loại: {value['phan_loai']}")
        
        if check == False :
          print("Không tìm được tên tương ứng !")
        break
      case _:
        print("Vui lòng chọn chức năng 1 hoặc 2")
        continue 
  
# Thống kê phân loại tuyến giao 
def thong_ke_phan_loai(order_list) :
  if not order_list :
    print("Hiện tại chưa có đơn hàng để phân loại")
    return
  hoa_toc = 0 
  duong_dai = 0 
  noi_vung = 0 
  noi_thanh = 0 
  for value in order_list:
    if value['phan_loai'] == "Hỏa tốc liên tỉnh"  :
      hoa_toc += 1
    elif value['phan_loai'] == 'Đường dài' :
      duong_dai += 1
    elif value['phan_loai'] == 'Nội vùng' :
      noi_vung += 1
    elif value['phan_loai'] == 'Nội thành' :
      noi_thanh += 1
      
  print("\n----- PHÂN LOẠI -----")
  print(f"Hỏa tốc liên tỉnh : {hoa_toc}")
  print(f"Đường dài : {duong_dai}")
  print(f"Nội vùng : {noi_vung}")
  print(f"Nội thành : {noi_thanh}")
  
def main() :
  
  order_list = [
    {
      'order_id' : 'OD001',
      'name' : 'Tran Minh Cuong',
      'gia_don_hang' : 1500000,
      'khoang_cach' : 25,
      'gia_van_chuyen' : 40000 ,
      'tong_tien' : 15400000 ,
      'phan_loai' : 'Đường dài'
    },
    {
      'order_id' : 'OD002',
      'name' : 'Tran Minh Bach',
      'gia_don_hang' : 1500000,
      'khoang_cach' : 25,
      'gia_van_chuyen' : 40000 ,
      'tong_tien' : 15400000 ,
      'phan_loai' : 'Đường dài'
    }
  ]
  
  while True :
    choice = input("""\n---- XỶ LÝ ĐƠN HÀNG ----
  1.Hiển thị danh sách đơn hàng
  2.Tiếp nhận đơn hàng mới 
  3.Cập nhật thông tin giao hàng
  4.Hủy đơn hàng 
  5.Tìm kiếm đơn hàng
  6.Thông kê phân loại tuyến giao 
  7.Thoát chương trình
Nhập lựa chọn của bạn(1-8):_""").strip()
    if not choice :
      print("Không được để trống")
      continue
    try :
      choice = int(choice)
    except ValueError :
      print("Vui lòng chọn số nguyên !!")
      continue
  
    match choice :
      case 1 :
        seen(order_list)
      case 2 :
        add_order(order_list)
      case 3 :
        update_order(order_list)
      case 4 :
        delete_order(order_list)
      case 5 :
        tim_kiem(order_list)
      case 6 :
        thong_ke_phan_loai(order_list)
      case 7 :
        print("Cảm ơn vì đã sử dụng ")
        break
      case _:
        print("Vui lòng chọn chức năng từ 1 đến 8")
        continue
  
  
  
main()