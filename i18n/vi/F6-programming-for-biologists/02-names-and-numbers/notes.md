---
title: Ghi chú
source: content/F6-programming-for-biologists/02-names-and-numbers/notes.md
source_hash: "66b4593c"
translator: agent:f6-ch02
reviewed_by: ""
---

## Bàn về nó

1. Go không cho cộng một số nguyên với một số dấu phẩy động, và nó từ chối một biến không ai dùng tới. Các ngôn ngữ khác cho cả hai lọt qua. Khi nào thì trong phòng thí nghiệm một người giúp việc nghiêm khắc tốt hơn, và khi nào sự nghiêm khắc chỉ làm mất thời gian?
2. Nhóm của bạn có 40 bảng dữ liệu của mười năm qua. Trong một nửa số bảng, khối lượng tính bằng g, trong nửa kia tính bằng kg, còn tiêu đề thì ghi "khối lượng". Làm sao bạn tìm ra bảng nào là bảng nào? Điều gì bạn sẽ không bao giờ dám tự cho là đúng?

## Lịch sử

Ý tưởng về một con số có dấu phẩy di chuyển được đã có trước hầu hết các máy tính. Konrad Zuse hoàn thành cỗ máy Z3 của ông ở Berlin năm 1941. Nó đã tính với số dấu phẩy động nhị phân gồm 22 chữ số bật tắt [@wikiz3]. Suốt một thời gian dài, mỗi hãng làm máy có dạng số riêng, và cùng một chương trình có thể cho kết quả khác nhau trên hai chiếc máy. Dạng chung mà Go dùng cho `float64` là chuẩn IEEE 754 [@gospec2026]. David Goldberg viết bài hướng dẫn mà nhiều người lập trình vẫn đọc khi một tổng trông kì lạ [@goldberg1991].

Các hằng số chính xác, thứ đã khiến dòng đầu tiên của chương trình nói `0.3`, là một lựa chọn của những người làm ra Go. Một trong số họ, Rob Pike, giải thích nó bằng một mong muốn: các con số trong văn bản của chương trình nên là những con số, như trên giấy, cho đến khi một chiếc hộp nhận lấy chúng [@pikeconstants2014].

## Ý này được dùng ở đâu

Chương 7, Tệp và bảng, cho mỗi cột của một bảng 344 con chim cánh cụt một cái tên và một kiểu. Từ Chương 6 trở đi, mọi kiểm thử của một phép tính đều dùng một dung sai.

## Sách khác

- *The Go Programming Language* có một chương về các kiểu cơ bản của Go, dành cho người đọc muốn biết hết [@donovan2015].
- *Introduction to Bioimage Analysis* cho thấy bằng nhiều hình ảnh rằng kiểu của một bức ảnh làm gì với nó, và cuốn sách này đọc miễn phí [@bankheadpoint2022].

## Các bài báo chính

- Những con chim cánh cụt ở Trạm Palmer, và cách người ta cân chúng [@gorman2014].
- Hệ gene của các loài cá phổi [@schartl2024].
