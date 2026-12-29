---
title: Hệ gene trong một tệp, qua các thang
source: content/F6-programming-for-biologists/08-sequences/07-genome-in-a-file-across-scales.md
source_hash: "7e731520"
translator: agent:f6-ch08
reviewed_by: ""
---

Hãy đọc mỗi giây một chữ cái, ngày cũng như đêm, không nghỉ. Một hệ gene sẽ giữ bạn bận bao lâu? Mỗi chữ cái chiếm một byte trong tệp, nên cũng số đếm ấy cho biết kích thước của tệp.

| Hệ gene của ai | Số chữ cái | Kích thước tệp | Đọc thành tiếng |
| --- | --- | --- | --- |
| phage lambda [@sanger1982] | 48 502 | khoảng 49 kB | 13 giờ rưỡi |
| *Escherichia coli* K-12, vật chủ của nó [@blattner1997] | 4 639 221 | khoảng 4,6 MB | 54 ngày |
| một con người, một bộ nhiễm sắc thể [@nurk2022] | khoảng 3,055 tỉ | khoảng 3,1 GB | 97 năm |

Hàm `readFasta` đọc được cả ba. Điều thay đổi là ý nghĩa của các câu trả lời.

**Một vi khuẩn.** Hệ gene của *E. coli* dài gấp 96 lần, nên ngẫu nhiên có số chỗ để thử gấp 96 lần. Bốn chữ cái của nó thường gặp gần như nhau, giống như ở lambda. Vì thế với cùng giới hạn ấy, ta chờ đợi khoảng $96 \times 9.55 \approx 920$ khung do ngẫu nhiên. Những người đọc hệ gene này đã liệt kê 4 288 gene mã hoá protein trong đó [@blattner1997]. Hệ gene dài hơn cần một giới hạn chặt hơn, hoặc cần bằng chứng khác.

**Một động vật.** Năm 1977, Louise Chow và các cộng sự xem xét các thông điệp mà một virus tạo ra trong tế bào người. Phần đầu của mỗi thông điệp đến từ ba chỗ nằm xa nhau trên DNA [@chow1977]. Gene của chính chúng ta cũng được viết theo cách này. Một gene người có trung bình khoảng chín mảnh, và phần lớn các mảnh ngắn hơn 200 chữ cái [@sakharkar2004]. Tế bào chép cả đoạn dài rồi nối các mảnh lại.

Vậy `openFrames` sẽ tìm thấy gì trong một gene người? Một mảnh 200 chữ cái có nhiều nhất 66 codon, còn giới hạn của ta là 100. Chương trình sẽ chạy mà không báo lỗi nào, và bỏ qua phần lớn gene của chúng ta. Trước khi dùng một chương trình cho một sinh vật khác, hãy hỏi nó đang coi điều gì là hiển nhiên.

::: check chk:f6-08-scale-of-chance
Bạn muốn có nhiều nhất một khung do ngẫu nhiên trong toàn bộ hệ gene của *E. coli*. Mỗi codon thêm vào giới hạn nhân con số ấy với khoảng $61/64$. 200 codon có đủ không, hay bạn cần khoảng 250?
:::
