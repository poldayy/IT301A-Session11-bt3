from mau_in import make_templates, add_template, check_template

def main():
    templates = make_templates()
    while True:
        print('\n===== SAPO - MẪU IN HÓA ĐƠN =====\n1. Xem các mẫu in\n2. Thêm mẫu in\n3. Kiểm tra một mẫu\n4. Thoát')
        choice = input('Chọn chức năng (1-4): ').strip()
        if choice == '1':
            for i, template in enumerate(templates, 1):
                print(f'{i}. {template}')
        elif choice == '2':
            valid, message = add_template(templates, input('Mẫu in: '))
            print('Thêm mẫu in thành công' if valid else message)
        elif choice == '3':
            print('1. Chỉ báo đúng/sai  2. Chi tiết lỗi')
            mode = input('Chọn cách kiểm tra: ').strip()
            if mode not in ('1', '2'):
                print('Lựa chọn không hợp lệ')
                continue
            valid, message = check_template(input('Mẫu in: '))
            print(message if mode == '2' else ('Hợp lệ' if valid else 'Không hợp lệ'))
        elif choice == '4':
            print('Thoát chương trình')
            break
        else:
            print('Lựa chọn không hợp lệ')

if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nThoát chương trình')
