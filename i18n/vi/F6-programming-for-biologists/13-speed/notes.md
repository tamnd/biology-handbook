---
title: Ghi chú
source: content/F6-programming-for-biologists/13-speed/notes.md
source_hash: "0ce34edd"
translator: agent:f6-ch13
reviewed_by: ""
---

## Bàn về nó

1. Hãy nghĩ tới một việc hằng ngày tăng theo bình phương của số người, chẳng hạn tìm một ngày hợp với tất cả mọi người. Nhóm của bạn tránh những cặp nhiều vô kể ấy bằng cách nào?
2. Một chương trình tiết kiệm cho bạn mỗi tuần một giờ, mà bạn không hiểu nó làm việc ra sao. Bạn cần thấy gì trước khi đưa kết quả của nó vào một báo cáo?

## Lịch sử

Tìm kiếm nhị phân trông giản dị đến mức không ai ngờ có lỗi trong đó. Năm 2006, Joshua Bloch, người từng làm thư viện của ngôn ngữ Java, kể một câu chuyện khác. Khi một danh sách có khoảng một tỉ giá trị, tổng của `low` và `high` có thể lớn quá sức chứa của ô, như trong Chương 2, Tên và số. Lỗi này đã nằm chờ trong thư viện khoảng chín năm. Cũng trang ấy dẫn cuốn sách của Jon Bentley: phép tìm kiếm nhị phân đầu tiên được công bố năm 1946, và phép đầu tiên đúng với mọi độ dài thì mãi tới năm 1962 mới có [@bloch2006]. Trong chương trình của ta, các ô có 64 bit, và không danh sách nào ngày nay tới gần giới hạn ấy.

Năm 1990, Stephen Altschul và các cộng sự công bố BLAST, một cách nhanh để so một trình tự với nhiều trình tự khác. Phương pháp này bỏ đi một chút chắc chắn để được nhanh hơn nhiều: nó cho kết quả gần với chỗ khớp tốt nhất và có thể bỏ sót một chỗ khớp yếu [@altschul1990]. Phiên bản năm 1997 nhanh hơn phiên bản đầu khoảng ba lần [@altschul1997].

Với bài báo năm 1967 của Gene Amdahl, chúng tôi chỉ xem được bản ghi thư mục, chưa đọc được toàn văn [@amdahl1967].

## Ý này được dùng ở đâu

Chương 14, Đọc Python, cho thấy những phép tính trên cả một mảng, và chúng nhanh vì vòng lặp chạy bên trong một thư viện đã làm sẵn. Các thế giới của Chương 12, Một thế giới nhỏ, chậm đi khi mỗi con vật nhìn mọi con vật khác. Giờ bạn biết hình dạng của sự tăng ấy, và cách chữa là một lưới ngăn kéo.

## Sách khác

- *The Go Programming Language*, của Alan Donovan và Brian Kernighan, có hai chương về goroutine và các ô dùng chung, và một phần về benchmark [@donovan2015].
- "Data Race Detector" là trang về công cụ `-race`, với ví dụ về những tranh chấp thường gặp [@gorace2026].

## Các bài báo chính

- S. F. Altschul và các cộng sự, "Basic local alignment search tool" (1990) [@altschul1990].
- H. Li và R. Durbin, "Fast and accurate short read alignment with Burrows-Wheeler transform" (2009), được đọc miễn phí. Phần mở đầu của bài so các cách tìm vị trí cho một đoạn đọc, và giờ bạn đã biết hai cách trong số đó [@li2009].
