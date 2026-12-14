import subprocess
import sys
from pathlib import Path
from mau_in import *

def run():
    assert all(check_template(t)[0] for t in make_templates())
    assert check_template('([)]') == (False, "Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2")
    assert check_template('Giảm (10%]')[1] == "Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6"
    print('1. Ngoặc: đạt')
    assert check_template('"{" "}"')[0]
    assert check_template('  "abc')[1].startswith('Vị trí 1:')
    print('2. Nháy kép: đạt')
    assert check_template('a)(')[1].startswith('Vị trí 2:')
    assert check_template('{[(')[1] == "Vị trí 3: dấu '(' chưa được đóng"
    print('3. Lỗi đầu tiên: đạt')
    templates = make_templates()
    for text in (' ', 'a'*201, '([)]'):
        assert not add_template(templates, text)[0]
    assert len(templates) == 3
    assert add_template(templates, '  {}  ')[0] and templates[-1] == '{}'
    assert check_template('a'*200)[0]
    print('4. Thêm mẫu và giới hạn: đạt')
    result = subprocess.run([sys.executable, str(Path(__file__).with_name('main.py'))], input='1\n3\n2\nTổng: {tong_tien\n3\n2\nGiảm (10%]\n3\n1\nPhí ship)\n2\n([)]\n3\n9\n9\n4\n', text=True, encoding='utf-8', capture_output=True, env={**__import__('os').environ, 'PYTHONIOENCODING':'utf-8'}, timeout=10)
    assert result.returncode == 0, result.stderr
    for expected in ('Khách: {ten_khach}', "Vị trí 7: dấu '{' chưa được đóng", "Vị trí 10: dấu ']' không khớp", 'Không hợp lệ', 'Vị trí 3:', 'Lựa chọn không hợp lệ', 'Thoát chương trình'):
        assert expected in result.stdout, expected
    print('5. CLI: đạt')

if __name__ == '__main__':
    run()
