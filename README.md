# 8-Bit Jumping Game

## Mô tả
Đây là một game 8-bit đơn giản được xây dựng với Python và Pygame. Nhân vật chính cần nhảy lên xuống để tránh các chướng ngại vật di chuyển từ phải sang trái.

## Gameplay
- **Mục tiêu**: Tránh các chướng ngại vật để đạt điểm số cao nhất
- **Nhân vật**: Hình vuông vàng ở giữa màn hình
- **Chướng ngại vật**: Các hình chữ nhật đỏ di chuyển từ phải sang trái
- **Độ khó**: Tăng dần theo thời gian khi bạn tránh được nhiều chướng ngại vật

## Cài đặt

### Yêu cầu
- Python 3.7+
- pip

### Hướng dẫn cài đặt

1. Clone repository:
```bash
git clone https://github.com/hoangsonhai571999-bot/hoangsonguyennn.git
cd hoangsonguyennn
git checkout game-8bit
```

2. Cài đặt các thư viện cần thiết:
```bash
pip install -r requirements.txt
```

3. Chạy game:
```bash
python game.py
```

## Điều khiển
- **Mũi tên trái (←)**: Di chuyển nhân vật sang trái
- **Mũi tên phải (→)**: Di chuyển nhân vật sang phải
- **Spacebar**: Nhảy
- **R**: Chơi lại khi game kết thúc

## Tính năng
- ✅ Vật lý nhảy thực tế với trọng lực
- ✅ Chướng ngại vật được sinh ngẫu nhiên
- ✅ Hệ thống điểm số
- ✅ Độ khó tăng dần
- ✅ Giao diện 8-bit đơn giản và sạch sẽ

## Cấu trúc mã

### Class Player
- Quản lý nhân vật chính
- Xử lý input từ người chơi
- Tính toán vật lý (trọng lực, nhảy, di chuyển)

### Class Obstacle
- Quản lý các chướng ngại vật
- Cập nhật vị trí
- Kiểm tra va chạm

### Class Game
- Quản lý trò chơi chính
- Xử lý logic trò chơi
- Vẽ các phần tử trên màn hình
- Quản lý điểm số và trạng thái game

## Mở rộng trong tương lai
- [ ] Thêm âm thanh và hiệu ứng
- [ ] Thêm các loại chướng ngại vật khác
- [ ] Thêm power-up
- [ ] Thêm menu chính
- [ ] Lưu điểm số cao
- [ ] Thêm các cấp độ

## Tác giả
hoangsonhai571999-bot

## License
MIT
