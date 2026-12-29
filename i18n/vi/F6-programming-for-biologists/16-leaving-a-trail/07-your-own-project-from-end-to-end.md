---
title: Dự án của riêng bạn, từ đầu đến cuối
source: content/F6-programming-for-biologists/16-leaving-a-trail/07-your-own-project-from-end-to-end.md
source_hash: "47f063e9"
translator: agent:f6-ch16
reviewed_by: ""
---

Ở chương đầu, một chương trình nói xin chào với một tế bào. Cột mốc của cả tập là một chương trình có bài kiểm thử, đọc một bộ dữ liệu công khai, trả lời một câu hỏi của sinh học và vẽ ra hình. Nó cho cùng kết quả trên máy tính của một người lạ. Đàn chim sẻ cho thấy nó trông ra sao khi đã xong.

## Tờ giấy trước cửa

Một người lạ mở thư mục và thấy một tệp tên là `README.txt`. Nó nên trả lời mọi điều họ cần trong phút đầu tiên:

```text file=examples/F6/c16sparrows/session.txt region=readme
$ cat README.txt
Question: in which months of 2023 did people in Viet Nam
report tree sparrows (Passer montanus)?

Run:     go run . records.csv
Expect:  1263 records, the picture months.svg, the note run.txt
Data:    records.csv, asked from GBIF on 29 December 2026
Credit:  see CREDIT.txt (the data are CC BY 4.0)
Code:    see LICENSE.txt
```

Dòng bắt đầu bằng `Expect`, nghĩa là "sẽ thấy", là dòng mà phần lớn mọi người bỏ sót. Thiếu nó, người lạ có thể chạy chương trình mà vẫn không biết nó có chạy đúng không.

## Hãy làm người lạ

Bạn thử được điều này mà không cần ai khác. Hãy tạo một bản sao bằng `git clone`. Lệnh này cho một thư mục mới có mọi thứ nằm trong các *commit*, và không có gì khác. Rồi làm theo tờ giấy:

```text file=examples/F6/c16sparrows/session.txt region=stranger
$ git clone sparrows stranger
Cloning into 'stranger'...
done.
$ cd stranger
$ go test .
ok      sparrows    0.394s
$ go run . records.csv | tail -1
1263 records
$ git status --short
```

Lệnh cuối là vị giám khảo nghiêm khắc. Lần chạy đã ghi lại hình vẽ và tờ ghi chép, và `git status` không thấy chúng khác bản đã lưu, không khác một chữ cái nào. Vậy bản sao đã cho cùng hình vẽ, cùng ghi chép, cùng bản Go và cùng bảng.

Nếu bạn quên *commit* một tệp thì đây là lúc bạn nhận ra, khi tệp ấy vẫn còn trong tay. Cách thử tốt hơn là một người lạ thật với một máy tính khác. Ở đó dòng đầu của `run.txt` sẽ khác, và thế là đúng, vì máy tính khác. Hình vẽ thì không được khác.

## Hình vẽ nói gì

@fig:f6-16-sparrow-months trả lời câu hỏi mà ta đã đặt, và nó dụ bạn trả lời một câu hỏi khác.

::: figure fig:f6-16-sparrow-months {fig=f6-16-sparrow-months width=1 alt="Mười hai cột cho các bản ghi chim sẻ ở Việt Nam trong năm 2023. Tháng 3 có nhiều nhất, 217 bản ghi, và tháng 9 có ít nhất, 16 bản ghi. Một con chim sẻ đậu trên cột của tháng 8."}
Số bản ghi chim sẻ ở Việt Nam trong từng tháng của năm 2023, tổng cộng 1 263. Chương trình của chương làm ra một hình như thế trong tệp `months.svg`; hình này được vẽ lại cho trang sách từ cùng một bảng [@gbifsparrow2026].
:::

Có 217 bản ghi trong tháng 3 và 16 trong tháng 9. Phải chăng chim sẻ bỏ đi vào mùa hè? Một bản ghi cần một con chim và cần cả một người có điện thoại. Chim sẻ sống bên nhà người quanh năm. Thứ thay đổi từ tháng này sang tháng khác rất có thể là số người để mắt đến chúng, vào ngày nghỉ, trong các chuyến đi và vào những ngày nhiều người ngắm chim cùng đếm.

Bạn có thể kiểm tra phỏng đoán này: hãy chia cho số bản ghi của mọi loài chim trong cùng tháng.

## Sợi chỉ của cả tập

Mỗi chương đã cho một mảnh. Ở đây chúng đứng theo thứ tự sử dụng.

| Bước | Bạn làm gì | Chương |
| --- | --- | --- |
| 1. Hỏi | viết một câu hỏi mà một cái bảng trả lời được, và điều bạn chờ đợi | 1, và Tập F4 |
| 2. Lấy | tìm dữ liệu, đọc giấy phép, niêm phong tệp gốc | 7, 16 |
| 3. Bắt đầu dấu vết | `git init`, *commit* đầu tiên có dữ liệu gốc và README | 16 |
| 4. Thử bằng tay | mười hàng trên giấy: đó là bài kiểm thử đầu tiên của bạn | 3, 5, 6 |
| 5. Đọc | một hàm đọc bảng và ghi lại từng hàng mà nó bỏ ra | 4, 7 |
| 6. Trả lời | một hàm cho câu trả lời, kèm bài kiểm thử; một *commit* | 2 đến 6; 8 và 9 cho các trình tự |
| 7. Nghi ngờ | một phép hoán vị, một phép bootstrap hay một mô phỏng, nếu bạn cần | 11, 12 |
| 8. Vẽ | mọi điểm nếu được, đơn vị trên các trục | 10 |
| 9. Để lại | `run.txt`, giấy phép, lời ghi công, tạo bản sao rồi chạy | 16 |

Hãy bắt đầu nhỏ. "Lá ở phía râm có dài hơn không?" là một câu hỏi tốt, và 60 hàng là đủ. Với một nghiên cứu lớn hơn, bạn còn viết một [[data-management-plan>|kế hoạch cho dữ liệu]] trước lần đo đầu tiên, và Tập F16 chỉ cách làm.

::: check chk:f6-16-silent-status
Trong bản sao của người lạ, lệnh cuối in ra ` M months.svg`. Chữ `M` nghĩa là "modified", đã bị sửa. Chuyện gì đã xảy ra, và đó có phải là một lỗi không?
:::
