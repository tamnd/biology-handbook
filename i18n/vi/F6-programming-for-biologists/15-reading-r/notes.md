---
title: Ghi chú
source: content/F6-programming-for-biologists/15-reading-r/notes.md
source_hash: "4f2b8818"
translator: agent:f6-ch15
reviewed_by: ""
---

## Cùng trò chuyện

1. Với một trung bình có lỗ hổng, R cho NA, còn pandas bỏ qua lỗ hổng. Bạn sẽ chọn cách nào cho một lớp người mới học, và cách nào cho một bệnh viện?
2. Một bài báo in một công thức và không có tập lệnh. Một bài khác in một tập lệnh dài 900 dòng và không có công thức. Bạn hiểu bài nào trước, và bạn kiểm tra được bài nào?

Một thứ để cho bạn bè xem: vẽ đám mây của @fig:f6-15-one-or-three ra giấy thành ba đống điểm rời. Hãy nhờ bạn mình kẻ một đường qua tất cả, rồi kẻ mỗi đống một đường.

## Lịch sử

Ý tưởng về một ngôn ngữ kí hiệu ngắn cho các mô hình già hơn R. Năm 1973, G. N. Wilkinson và C. E. Rogers công bố một cách viết mô hình cho một thí nghiệm bằng vài dấu đặt giữa tên các biến [@wilkinsonrogers1973].

Bản thân R bắt đầu với Ross Ihaka và Robert Gentleman ở Đại học Auckland. Năm 1996, họ mô tả nó là một ngôn ngữ để phân tích dữ liệu và vẽ đồ hoạ [@ihaka1996]. Nó đi theo một ngôn ngữ cũ hơn tên là S, mà tác giả chính là John Chambers. Cái tên R chơi chữ với S, và một phần đến từ tên của hai tác giả. Từ năm 1997, một nhóm người chăm sóc ngôn ngữ này, và mọi người được tự do dùng, đọc và sửa nó [@rfaq2026].

Ngữ pháp đồ hoạ là công trình của Leland Wilkinson, không phải là tác giả năm 1973. Hadley Wickham đưa nó vào các lớp và viết gói `ggplot2` [@wickham2010; @ggplot2book].

## Ý tưởng này được dùng ở đâu

Công thức mô hình trở lại mỗi khi bộ sách này gặp thống kê của sinh vật, nhất là trong Tập F14, nơi một công thức còn nói những hàng nào thuộc về cùng một cái cây hay một chiếc tổ. Trong tập này, chương cuối, Để lại dấu vết, nói cách giữ một tập lệnh sao cho năm năm sau nó vẫn chạy.

## Sách khác

- *R for Data Science*, của Hadley Wickham, Mine Çetinkaya-Rundel và Garrett Grolemund, dạy đường ống, khung dữ liệu và hình vẽ ngay từ trang đầu. Sách đọc miễn phí trên mạng [@wickham2023].
- Cuốn sách về gói `ggplot2`, của Hadley Wickham, Danielle Navarro và Thomas Lin Pedersen, giải thích từng phần của một hình vẽ. Sách này cũng đọc miễn phí trên mạng [@ggplot2book].
- *An Introduction to R*, của những người làm ra R, ngắn và chính xác. Nó đi kèm với ngôn ngữ [@rintro2026].

## Các bài báo chính

- K. B. Gorman, T. D. Williams và W. R. Fraser (2014) là nghiên cứu về những con chim cánh cụt ấy. Hãy đọc phần thống kê của bài với chương này trong đầu. Để phân biệt con đực và con cái, các tác giả so sánh 15 mô hình, và mỗi mô hình đều viết được thành một công thức [@gorman2014].
- H. Wickham, "A Layered Grammar of Graphics" (2010), giải thích vì sao một hình vẽ là tổng của các lớp [@wickham2010].
- J. Lai và các đồng nghiệp (2019) đếm các công cụ của ngành sinh thái học trong hơn 60 000 bài báo [@lai2019].
