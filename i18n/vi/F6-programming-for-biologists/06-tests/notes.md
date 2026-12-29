---
title: Ghi chú
source: content/F6-programming-for-biologists/06-tests/notes.md
source_hash: "f03c35e1"
translator: agent:f6-ch06
reviewed_by: ""
---

## Bàn về nó

1. Phòng thí nghiệm trong câu chuyện mở đầu đã tìm ra lỗi của mình, viết thư cho tạp chí và rút lại năm bài báo. Làm như vậy, một con người phải trả giá gì? Một phòng thí nghiệm có thể làm gì để một lá thư như thế dễ viết hơn?
2. Tạp chí có nên yêu cầu nộp cả bài kiểm thử của mỗi chương trình đã vẽ nên một hình không? Ai sẽ đọc chúng?

Một việc để thử: lấy một chiếc máy tính bỏ túi, một ứng dụng đếm bước chân, hoặc một chiếc cân nhà bếp. Tìm một đầu vào bạn đã biết đáp số, rồi thử nó. Sau đó hãy tìm một đầu vào làm nó sai.

## Lịch sử

Năm 1950, Richard Hamming mô tả cách thêm kí hiệu vào một thông điệp để máy tìm ra được kí hiệu sai và sửa lại cho đúng [@hamming1950]. Số chỗ khác nhau chính là cây thước trong công trình ấy. Năm 2008, Micah Hamady và các cộng sự dùng cùng ý tưởng đó cho DNA. Họ tạo ra những nhãn tám chữ cách nhau ít nhất là 3, và nhờ chúng đọc được 286 mẫu trong một lượt máy, trong đó có nước sông, suối nước nóng và không khí [@hamady2008].

Con bướm đêm năm 1947 không sinh ra từ "bug". Dòng ghi trong sổ viết "First actual case", trường hợp thật sự đầu tiên, và đó chỉ là một câu đùa với những người vốn đã dùng từ ấy. Grace Hopper, người bạn đã gặp ở Chương 1, kể chuyện này trong nhiều bài giảng, và nhờ thế nó trở nên nổi tiếng [@chmmoth].

## Ý này được dùng ở đâu

Chương 7, Tệp và bảng, kiểm thử một hàm đọc một bảng có chỗ trống. Chương 8, Trình tự, dùng những quy tắc giống ở @sec:a-rule-for-every-input: một mạch DNA được lật hai lần thì trở lại chính nó. Chương 11, Xúc xắc, hỏi làm sao kiểm thử một chương trình mà kết quả do ngẫu nhiên tạo ra. Chương 16, Để lại dấu vết, để một chiếc máy chạy tất cả các bài kiểm thử mỗi khi bạn lưu một phiên bản.

## Sách khác

- *The Go Programming Language*, của Alan Donovan và Brian Kernighan, có một chương về kiểm thử, đi tiếp từ chỗ chương này dừng lại [@donovan2015].
- Trang về gói `testing` của những người làm ra Go liệt kê mọi việc `t` làm được. Trang này còn mô tả *fuzzing*, trong đó máy thay đổi đầu vào một cách ngẫu nhiên và tìm đầu vào làm hỏng chương trình [@gotesting2026].

## Các bài báo chính

- G. A. Petsko, "And the second shall be first" (2007): ảnh trong gương, kể trong hai trang đọc miễn phí [@petsko2007].
- G. S. McMaster và W. W. Wilhelm, "Growing degree-days: one equation, two interpretations" (1997): điều xảy ra khi một phương pháp có một cái tên và hai ý nghĩa [@mcmaster1997].
- G. Wilson và các cộng sự, "Good enough practices in scientific computing" (2017): những thói quen nhỏ, trong đó có một bộ dữ liệu thử nhỏ. Các tác giả cố ý không đưa kiểm thử đơn vị vào danh sách, vì họ thấy ít người làm việc một mình chịu dùng nó. Hãy đọc lí do của họ, và tự quyết định xem chương này đã thuyết phục được bạn chưa [@wilson2017].
