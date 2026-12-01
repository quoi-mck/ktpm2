# KTPM Automation - Selenium & Page Object Model

## 1. Mục tiêu
Project dùng Selenium WebDriver để kiểm thử chức năng đăng nhập/đăng xuất của website e-commerce.
Mã nguồn được tổ chức theo Page Object Model: phần thao tác trình duyệt, locator và testcase được tách riêng.

## 2. Cấu trúc
```text
KTPM-automation/
├── src/
│   ├── core/
│   │   ├── browser.py
│   │   ├── locator_store.py
│   │   └── settings.py
│   └── pages/
│       ├── base_page.py
│       ├── home_page.py
│       └── signin_page.py
├── tests/
│   ├── conftest.py
│   └── test_signin.py
├── data/
│   └── login_cases.xlsx
├── config.yaml
├── locators.yaml
├── main.py
└── run_tests.py
```

## 3. Cài đặt
```bash
python -m pip install -r requirements.txt
```

## 4. Chạy kiểm thử
Chạy toàn bộ:
```bash
python main.py
```

Chạy riêng một nhóm:
```bash
python main.py --only valid_account
```

Hoặc:
```bash
python -m pytest -v tests
```

Chrome/Edge/Firefox được Selenium tự quản lý driver trong Selenium 4.

## 5. POM trong project
- `BasePage`: thao tác Selenium dùng chung.
- `HomePage`: các hành động trên trang chủ.
- `SignInPage`: hành động và kiểm tra liên quan đến đăng nhập.
- `tests/test_signin.py`: chỉ chứa luồng kiểm thử và assertion.
- `locators.yaml`: nơi tập trung locator để khi giao diện thay đổi có thể cập nhật mà không phải sửa testcase.

## 6. Lưu ý
Tài khoản demo nằm trong `config.yaml`. Khi sử dụng tài khoản thật, nên đặt `ADMIN_EMAIL` và `ADMIN_PASS` trong file `.env` thay vì commit thông tin đăng nhập.
