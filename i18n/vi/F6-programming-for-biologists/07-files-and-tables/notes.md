---
title: Ghi chú
source: content/F6-programming-for-biologists/07-files-and-tables/notes.md
source_hash: "caea9a23"
translator: agent:f6-ch07
reviewed_by: ""
---

## Cùng trò chuyện

1. Các tác giả của bảng chim cánh cụt để hai con chưa được đo ở lại trong tệp, với NA ở mỗi ô. Họ đã có thể bỏ chúng đi. Người đọc được gì từ hai hàng trống?
2. Một người bạn làm sạch một bảng bằng tay trong một buổi chiều. Bạn viết một chương trình mất hai buổi chiều. Trong những trường hợp nào thì bạn của bạn đúng?

Một thứ để cho bạn bè xem: mở `penguins-raw.csv` bằng một chương trình hiện văn bản thuần, cùng nhau tìm dòng 5, và để bạn mình đoán chuyện gì đã xảy ra ở chiếc tổ ấy.

## Lịch sử

Những bảng có dấu phẩy già hơn mọi quy tắc dành cho chúng. Các chương trình đã ghi ra chúng suốt nhiều năm, mỗi chương trình một kiểu, trước khi Yakov Shafranovich gom dạng chung lại trong RFC 4180 vào tháng 10 năm 2005. Văn bản tự nhận là để thông tin: nó tả điều mà phần lớn chương trình làm và không ra lệnh gì [@rfc4180]. Vì thế bạn vẫn gặp những tệp dùng dấu chấm phẩy thay cho dấu phẩy.

Dạng của một bảng có lịch sử riêng. Năm 2014, Hadley Wickham đặt tên cho một thói quen mà những người phân tích dữ liệu đã có từ lâu, mỗi cột một biến và mỗi hàng một quan sát, và gọi dữ liệu như thế là *tidy*, gọn gàng [@wickham2014].

Những con chim cánh cụt được đo cho một nghiên cứu về việc con đực và con cái của ba loài khác nhau ra sao về kích thước và thức ăn [@gorman2014]. Allison Horst và các đồng nghiệp đưa bảng vào một gói để dạy học, ai dùng vào việc gì cũng được [@horst2020].

## Ý tưởng này được dùng ở đâu

Trong tập này, bảng chim cánh cụt sạch sẽ còn trở lại. Chương 10, Hình vẽ từ dữ liệu, vẽ chúng. Chương 11, Ngẫu nhiên trong máy, rút mẫu từ chúng. Chương 14 và Chương 15 làm cùng những bước này trong Python và trong R, nơi một dòng đọc cả tệp và các câu hỏi vẫn như cũ.

## Sách khác

- *R for Data Science*, của Hadley Wickham, Mine Çetinkaya-Rundel và Garrett Grolemund, có một chương về dữ liệu gọn và một chương về giá trị khuyết. Sách đọc miễn phí trên mạng và dùng ngôn ngữ của Chương 15 [@wickham2023].
- Các trang "Organizing data in spreadsheets" của Karl Broman là một bộ quy tắc ngắn cho những người gõ bảng bằng tay. Chúng miễn phí [@bromandataorg].

## Các bài báo chính

- K. B. Gorman, T. D. Williams và W. R. Fraser (2014) là nghiên cứu đứng sau bảng. Hãy đọc phần "Methods" bên cạnh dòng tiêu đề của tệp và tìm nguồn của mỗi cột [@gorman2014].
- H. Wickham, "Tidy Data" (2014), là bài báo đã đặt tên cho dạng bảng này. Hãy đọc phần tóm tắt của nó trước [@wickham2014].
