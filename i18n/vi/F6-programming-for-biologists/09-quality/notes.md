---
title: Ghi chú
source: content/F6-programming-for-biologists/09-quality/notes.md
source_hash: "c74f571c"
translator: agent:f6-ch09
reviewed_by: ""
---

## Nói về nó

1. Một kết quả dựa trên 800 đoạn đọc, và 200 đoạn đã bị để riêng. Bạn muốn thấy ba câu nào về 200 đoạn ấy trong báo cáo?
2. Tệp chứa các đoạn đọc gốc rất lớn. Bạn có xoá nó sau khi cắt không? Khi đó bạn sẽ không bao giờ làm lại được điều gì?

Một thứ để thử cùng bạn bè: viết 20 chữ cái lên một tấm thẻ và đọc to chúng qua một căn phòng ồn ào. Người bạn viết lại từng chữ cái và cho nó một điểm từ 0 đến 40, tuỳ mức chắc chắn. Hãy tính số chữ cái sai kì vọng từ các điểm, rồi so hai tấm thẻ. Các mức ngờ có trung thực không?

## Lịch sử

Chương trình phred, nơi điểm số này lấy tên, đọc các đường vẽ có màu của những chiếc máy đời trước vào những năm 1990. Các tác giả cho mỗi chữ cái một xác suất lỗi, và họ thử các xác suất ấy trên DNA đã biết trước các chữ cái [@ewing1998].

Định dạng FASTQ không có một bài báo khai sinh. Theo một lời kể về sau, Jim Mullikin nghĩ ra nó vào khoảng năm 2000 ở Viện Wellcome Trust Sanger, và nó truyền từ người này sang người khác. Trong vài năm, một nhà sản xuất máy cộng 64 vào điểm chứ không cộng 33, nên cùng một kí hiệu có hai mức ngờ, tuỳ tuổi của tệp [@cock2010]. Một chương trình dùng nhầm con số không đưa ra thông báo nào.

48 502 chữ cái của phage lambda được công bố năm 1982 [@sanger1982]. Ngày nay chính văn bản ấy làm tờ đáp án cho các máy mới.

## Nơi ý tưởng được dùng

- Mỗi kho lưu trữ DNA công khai cất các kí hiệu cùng với các chữ cái, để người khác có thể đánh giá chúng.
- Người ghép các đoạn đọc thành hệ gene dùng điểm làm trọng số. Tập G5 đi tiếp từ đây.

## Sách khác

- *The Go Programming Language* nói thêm về văn bản, byte và việc đọc tệp [@donovan2015]. *Scanner* được mô tả trong tài liệu của gói `bufio` [@gobufio2026], còn `Pow` và `Log10` trong tài liệu của gói `math` [@gomath2026].

## Các bài báo chính

- Điểm và phép thử của chúng [@ewing1998].
- Định dạng FASTQ, các biến thể và các cái bẫy của nó [@cock2010].
- Vì sao cộng các xác suất mà không cộng các điểm [@edgar2015].
- Loại máy trong chương này đọc bằng cách dựng ra sao [@bentley2008], và lỗi của nó thay đổi thế nào dọc theo đoạn đọc [@schirmer2015; @pfeiffer2018].
- Hệ gene của phage lambda [@sanger1982].
