---
title: Ghi chú
source: content/F6-programming-for-biologists/10-pictures-of-data/notes.md
source_hash: "b98002f0"
translator: agent:f6-ch10
reviewed_by: ""
---

## Nói về nó

1. Một hình ở trang nhất của một tờ báo có một cột bắt đầu cao hơn số 0 rất nhiều. Con số nào trong đó cũng đúng. Đó là một lời nói dối, một lỗi, hay không phải cả hai?
2. Trong hình của chúng ta, chim Gentoo đứng riêng. Với những con chim nào thì bạn tin một chương trình gọi tên loài từ cánh chèo và khối lượng?

Hãy thử: viết một sinh vật bằng SVG lên một tấm thẻ, với năm hay sáu hình, rồi để một người bạn vẽ nó lên giấy kẻ ô. Ai đã mắc lỗi, người viết hay cỗ máy?

## Lịch sử

Trong một bài báo năm 1833, John Herschel đặt các số đo về sao đôi lên giấy kẻ ô, mỗi số đo theo thời điểm của nó, và dùng mắt vẽ một đường cong trơn qua chúng. Michael Friendly gọi đó là lần mô tả đầu tiên của ý tưởng về biểu đồ phân tán [@friendly2008].

Năm 1984, William Cleveland và Robert McGill nhờ nhiều người đọc các con số từ những loại đồ thị khác nhau, và đo xem họ đọc lệch bao nhiêu. Hai ông xếp các nhiệm vụ theo thứ tự, và khuyên dùng biểu đồ chấm thay cho cột và bánh tròn [@cleveland1984].

## Nơi ý tưởng được dùng

- Trong một bài báo nghiên cứu, các hình thường do một chương trình vẽ, và chương trình ấy được giữ cùng dữ liệu. Khi một hàng được sửa, một lệnh vẽ lại tất cả.
- Trong phòng thí nghiệm, một thiết bị có đèn riêng đo xem bao nhiêu ánh sáng của một màu đi qua một chiếc cốc nhỏ. Nó dùng một mẫu trắng và một đường chuẩn như bạn.
- Bản đồ mưa, nhiệt độ và số loài dùng thang màu. Một bài báo đọc miễn phí cho thấy dải cầu vồng gây ra những sai lầm gì [@crameri2020].

Các chương trình và các gói vẽ hình làm công việc của chương này bằng ít dòng hơn. Chương 15, Đọc R, cho thấy một trong số đó.

## Sách khác

- *The Go Programming Language* có một ví dụ dài hơn ghi ra SVG, và nói thêm về `io.Writer` [@donovan2015].

## Các bài báo chính

- Chim cánh cụt ở quần đảo Palmer, và cách chúng được đo [@gorman2014]. Bảng này là dữ liệu mở [@horst2020].
- Đôi mắt của John Dalton, hai thế kỉ sau [@hunt1995], và cách nhìn của ông phổ biến đến đâu [@birch2012].
- Vì sao biểu đồ cột cho các lượng đo được che giấu quá nhiều [@weissgerber2015].
- Phẩm màu thực phẩm và một chiếc điện thoại trong lớp học [@kehoe2013], và một phép thử protein làm theo cùng cách [@gee2017].
