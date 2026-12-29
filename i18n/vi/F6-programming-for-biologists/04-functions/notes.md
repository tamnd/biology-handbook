---
title: Ghi chú
source: content/F6-programming-for-biologists/04-functions/notes.md
source_hash: "0da368c2"
translator: agent:f6-ch04
reviewed_by: ""
---

## Nói về nó

1. Nhóm nghiên cứu trong câu chuyện mở đầu dùng một chương trình của riêng họ, và họ đã không nhận ra chương trình làm gì với một cái dấu. Bạn sẽ hỏi một chương trình những gì trước khi giao cho nó năm kết quả?
2. Một hàm từ chối một trình tự vì trong 48 502 chữ cái có một chữ là N. Một đồng nghiệp bảo thế là khó tính và vẫn muốn có câu trả lời. Với câu hỏi nào thì người ấy đúng, và với câu hỏi nào thì bạn đúng?

Một thứ để đố bạn bè: hãy vẽ trên giấy kẻ ô một quả bóng rộng 5 ô và một quả rộng 10 ô, rồi hỏi cần bao nhiêu quả nhỏ mới có thể tích bằng quả lớn. Sau đó hãy xếp một khối lập phương bằng 8 viên xúc xắc.

## Lịch sử

Năm 1950, nhà di truyền học Ronald Fisher hỏi tỉ lệ của một biến thể gene thay đổi ra sao dọc theo một dãy địa điểm, khi chọn lọc tự nhiên có lợi cho nó ở một đầu. Về một bảng số, Fisher cảm ơn "Dr. M.V. Wilkes and Mr. D.J. Wheeler, operating the EDSAC electronic computer", tức là hai người vận hành máy tính điện tử EDSAC [@fisher1950; @searls2010]. EDSAC là một trong những máy tính đầu tiên, được chế tạo ở Cambridge. Fisher được ghi nhận là người đầu tiên dùng máy tính trong sinh học [@searls2010].

Hai người vận hành chiếc máy đã gặp đúng bài toán của chương này. Nhiều người mang công việc tới cho họ, và những bước giống nhau cứ lặp lại. Vì thế họ giữ một thư viện gồm các bước đã viết một lần và đã chạy tốt. Năm 1952, tại một hội nghị ở Pittsburgh, David Wheeler trình bày về "the use of sub-routines in programmes", cách dùng các chương trình con trong chương trình [@wheeler1952]. Chương trình con chính là thứ mà ta gọi là hàm.

Trả lỗi về làm kết quả thứ hai là một thói quen của Go. Rob Pike, một trong những tác giả của ngôn ngữ này, giải thích ý ấy trong một bài ngắn mang tên "Errors are values", lỗi cũng là giá trị [@pike2015errors].

## Nơi ý này được dùng

Mọi chương sau của tập này đều làm từ các hàm. Chương 6, Kiểm thử, kiểm thử hàm `gcFraction` của chúng ta. Chương 12, Một thế giới nhỏ, đặt quy tắc của một quần thể vào một hàm và gọi nó cho từng thế hệ.

## Sách khác

- *The Go Programming Language*, của Alan Donovan và Brian Kernighan, có một chương về hàm với một phần hay về lỗi. Sách dành cho người đã biết lập trình đôi chút [@donovan2015].

## Các bài báo chính

- G. A. Petsko, "And the second shall be first" (2007), kể câu chuyện về cái dấu sai trong hai trang, và cái giá mà những người vốn đúng đã phải trả. Bài đọc miễn phí [@petsko2007].
- G. Wilson và cộng sự, "Good enough practices in scientific computing" (2017), có một phần ngắn về hàm: giữ cho chúng ngắn, đặt cho chúng những cái tên có nghĩa, và đừng chép lại [@wilson2017].
