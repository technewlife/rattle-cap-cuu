# Xếp bệnh nhân cấp cứu: lời hứa thiếu thì máy chấm cũng chịu

Mã nguồn trong video "Rattle: Anthropic ra ngôn ngữ mới, Rust có bị thay không?" của kênh
[TechNewLife](https://www.youtube.com/@TechNewLife).

Số 1 nặng nhất, phải lên trước.

| Thư mục | Nội dung | Kết quả |
| --- | --- | --- |
| `1-hua-thieu` | lời hứa chỉ có "đúng thứ tự", hàm vứt hết bệnh nhân | máy chấm cho qua |
| `2-hua-du` | thêm lời hứa "đủ người", hàm xếp làm đúng | máy chấm cho qua |
| `3-thu-gian-lan` | hàm vứt hết bệnh nhân, nộp cho lời hứa đủ | bị chặn |
| `4-lam-mat-nguoi` | hai người ngang mức thì mất một, ba bài test vẫn qua | bị chặn |
| `5-lam-ngay` | cùng lỗi đó bằng Python, thử lời hứa với 1.000 danh sách ngẫu nhiên | lộ lỗi ở lần 2 |
| `6-rust` | hàm vứt hết bệnh nhân bằng Rust, và lỗi đọc quá cuối danh sách | xem bên dưới |

## Làm ngay với Python (không cần cài thêm gì)

    cd 5-lam-ngay
    python test_vi_du.py
    python test_loi_hua.py

Bài đầu qua hết. Bài sau tìm ra một danh sách bị mất người. Thử sửa `xep.py` cho qua cả hai.

Cách thử này gọi là property-based testing. Nó thử nhiều, nhưng chưa phải chứng minh.

## Rust

    cd 6-rust
    rustc vut_het.rs && ./vut_het
    rustc phan_tu_10.rs && ./phan_tu_10 10

Chương trình đầu biên dịch và chạy bình thường dù làm mất hết người. Chương trình sau dừng vì đọc quá cuối danh sách.

## Chấm chứng minh bằng AnTT

Cần Linux x86-64, [rustup](https://rustup.rs/) và một trình biên dịch C. Theo tài liệu của AnTT,
lúc dựng mất khoảng 15 phút và 9 GB bộ nhớ. Video dùng `anthropics/rattle` ở commit `3237c149`;
Rattle còn là bản nghiên cứu nên bản mới hơn có thể cho kết quả khác.

    git clone https://github.com/anthropics/rattle
    cd rattle && git checkout 3237c149
    cd antt && cargo build --release -p antt -p antt-core

Rồi quay lại thư mục này:

    ./cham.sh /duong-dan/toi/rattle

Bản 1 và 2 có mã thoát 0. Bản 3 và 4 có mã thoát khác 0, đúng như video.
