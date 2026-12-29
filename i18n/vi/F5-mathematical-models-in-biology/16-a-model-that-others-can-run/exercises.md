---
title: Bài tập
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/exercises.md
source_hash: "b2455a0f"
translator: agent:f5-ch16
reviewed_by: ""
---

Một máy tính bỏ túi là đủ cho mọi bài. Phiên bản `1.0` của cây hướng dương là mô hình của @tbl:f5-16-parameters, và phiên bản `2.0` là mô hình của @tbl:f5-16-sheet.

::: exercise exr:f5-16-what-is-missing {level=1 kind=context}
Một bài báo bịa về bèo tấm viết: "Số cánh bèo tuân theo $\mathrm{d}N/\mathrm{d}t = rN(1 - N/K)$ với $r = 0.3$ và $K = 2000$. Chúng tôi giải phương trình trên máy tính. Hình cho thấy kết quả." Hình có một đường cong và không có con số nào trên các trục.

1. Hãy liệt kê những gì người lạ cần mà không tìm thấy.
2. Bạn sẽ hỏi xin thứ nào trước tiên, và vì sao?
:::

::: exercise exr:f5-16-day-fifty-six {level=1 kind=computation}
Hãy lấy đường cong năm 1919 với $H = 254.5$ xentimét, $K = 0.0421$ mỗi ngày và $t_{1/2} = 34.2$ ngày.

1. Tính chiều cao vào ngày 56 từ @eq:f5-16-paper-curve, từng bước một.
2. So nó với giá trị in 227,01 và giá trị đo 228,30 xentimét. Phép so nào kiểm tra việc bạn làm, và phép so nào kiểm tra mô hình?
3. Tính lại một lần nữa với luỹ thừa của e thay cho luỹ thừa của 10. Chiều cao sai bao nhiêu?
:::

::: exercise exr:f5-16-shares-of-455 {level=1 kind=data}
Trong 455 mô hình, 233 chạy đúng như đã in, 40 chạy sau khi được sửa, 13 chạy nhờ các tác giả giúp, và 169 không chạy chút nào [@tiwari2021].

1. Kiểm tra tổng, và tính bốn phần theo phần trăm.
2. Cuối cùng có bao nhiêu phần trăm mô hình chạy được?
3. Trong 169 mô hình, 52 mô hình thiếu tham số, 44 thiếu giá trị ban đầu, và 36 có các phương trình không ăn khớp. Có 29 mô hình mắc đúng hai lỗi trong số này cùng lúc, và 2 mô hình mắc cả ba. Bao nhiêu mô hình mắc ít nhất một lỗi? So với 70 mô hình không rõ lí do.
:::

::: exercise exr:f5-16-change-the-unit {level=1 kind=computation}
Tốc độ tăng trưởng của cây hướng dương là $r = 0.0969$ mỗi ngày.

1. Viết nó theo giờ.
2. Khi cây còn nhỏ, nó lớn gần như theo $\mathrm{d}h/\mathrm{d}t = r h$. Nó cần bao nhiêu ngày để cao gấp đôi? Dùng $\ln 2 = 0.693$.
3. Tính lại khoảng thời gian ấy từ $K = 0.0421$ mỗi ngày và $\log_{10} 2 = 0.301$. Sự trùng nhau cho bạn biết điều gì?
:::

::: exercise exr:f5-16-may-i {level=1 kind=context}
Với mỗi trường hợp, hãy nói bạn có được làm không, và phải làm gì. Dùng @tbl:f5-16-licences.

1. Bạn tìm thấy trên một trang mạng một chương trình không có giấy phép. Bạn muốn sửa hai dòng rồi công bố nó.
2. Bạn tìm thấy một hình theo CC BY. Bạn muốn dịch các nhãn của nó và in nó trong một cuốn sách để bán.
3. Bạn tìm thấy một mô hình theo CC0. Bạn muốn đưa nó vào mô hình lớn hơn của mình.
4. Bạn tìm thấy một chương trình theo giấy phép copyleft. Bạn muốn sửa nó và bán kết quả mà không cho xem mã nguồn.
:::

::: exercise exr:f5-16-half-the-week {level=2 kind=computation}
Hãy lấy phiên bản `1.0` của cây hướng dương: 8,92 xentimét lúc đầu, $r = 0.0969$ mỗi ngày, $H = 254.5$ xentimét.

1. Đi đến ngày 14 bằng hai bước thẳng, mỗi bước 7 ngày.
2. Đi đến ngày 14 bằng bốn bước thẳng, mỗi bước 3,5 ngày.
3. Công thức đóng cho 31,46 xentimét. Hai sai số lớn bao nhiêu, và nửa bước làm sai số nhỏ đi mấy lần?
4. Một người lạ báo 24,2 xentimét vào ngày 14. Bạn hỏi gì?
:::

::: exercise exr:f5-16-near-zero {level=2 kind=derivation}
Cho $f(z) = z/(\mathrm{e}^z - 1)$ với $z$ khác không.

1. Hãy chứng tỏ $f(-z) = f(z) + z$. Nhân cả trên và dưới với $\mathrm{e}^z$.
2. Tính $f(1)$ và $f(-1)$, rồi dùng chúng kiểm tra quy tắc của câu 1.
3. Một máy tính giữ ba chữ số thập phân của $\mathrm{e}^z$. Nó cho $f(0.02)$ bằng bao nhiêu, và giá trị thật đến ba chữ số thập phân là bao nhiêu? Quy tắc của câu 1 có thể đã cảnh báo bạn thế nào?
:::

::: exercise exr:f5-16-no-k-on-day-84 {level=2 kind=data}
Reed và Holland tìm $K$ bằng cách giải @eq:f5-16-paper-line theo $K$ cho từng ngày, với $H = 254.5$ xentimét và $t_{1/2} = 34.2$ ngày. Rồi họ lấy trung bình các kết quả, 0,0421 mỗi ngày [@reed1919].

1. Tính $K$ từ các chiều cao đo được: 36,36 xentimét vào ngày 14, 98,10 vào ngày 28 và 228,30 vào ngày 56.
2. Mô hình nói $K$ là một con số. Bạn nói gì về ba con số của mình?
3. Bài báo không có giá trị nào cho ngày 84, khi chiều cao trung bình là 254,50 xentimét. Vì sao?
:::

::: exercise exr:f5-16-four-strangers {level=2 kind=data}
Bốn người lạ chạy phiên bản `2.0` của cây hướng dương. Mỗi người mắc một lỗi. Họ báo các chiều cao này, tính bằng xentimét.

| Người lạ | Ngày 7 | Ngày 28 | Ngày 56 |
| --- | --- | --- | --- |
| tờ giấy của bạn | 20,6 | 94,5 | 228,6 |
| A | 14,8 | 31,3 | 75,6 |
| B | 18,2 | 86,4 | 224,5 |
| C | 20,6 | 93,7 | 223,6 |
| D | 20,2 | 90,0 | 227,3 |

1. Tìm lỗi của từng người. Các khả năng là: bắt đầu ở 10 xentimét, chiều cao cuối cùng cũ 254,5, bước thẳng một ngày, và một tốc độ bị chia cho 2,303.
2. Ngày nào phân biệt bốn người tốt nhất?
:::

::: exercise exr:f5-16-values-for-duckweed {level=2 kind=computation}
Bạn bàn giao một mô hình bịa về bèo tấm: $\mathrm{d}N/\mathrm{d}t = rN(1 - N/K)$ với 20 cánh bèo lúc đầu, $r = 0.3$ mỗi ngày và $K = 2{,}000$ cánh bèo. Nghiệm là $N(t) = K / \bigl( 1 + 99 \, \mathrm{e}^{-rt} \bigr)$.

1. Tính tốc độ thay đổi lúc đầu và số cánh bèo vào các ngày 5, 15 và 40.
2. Một người lạ coi 0,3 mỗi ngày là hằng số cho lôgarit thập phân, nên $r$ thật thành 0,691. Một người khác dùng $K = 2{,}200$. Trong ba ngày của bạn, ngày nào làm lộ lỗi nào?
3. Chọn ba giá trị kiểm tra, và cho một lí do cho từng giá trị.
:::

::: exercise exr:f5-16-one-figure-enough {level=2 kind=context}
Krishna Tiwari và cộng sự tính một mô hình là chạy lại được khi một hình của bài báo hiện ra [@tiwari2021]. Có những bài báo có sáu hình từ mô hình của mình.

1. Cho một lí do ủng hộ quy tắc này và một lí do chống lại nó.
2. Viết một quy tắc mà bạn thấy công bằng, trong một câu, sao cho hai người sẽ đếm như nhau.
:::

::: exercise exr:f5-16-a-week-or-an-afternoon {level=2 kind=estimation}
Nhóm cần khoảng một tuần cho mỗi mô hình trong 455 mô hình. Giả sử một tác giả cần một buổi chiều bốn giờ để viết một tờ giấy có giá trị kiểm tra.

1. 455 tuần là bao nhiêu năm làm việc, với một người làm 46 tuần mỗi năm?
2. 455 buổi chiều là bao nhiêu tuần 40 giờ?
3. Nếu các tác giả làm việc này thì rẻ hơn mấy lần? Con số nào trong ước lượng của bạn kém chắc chắn nhất?
4. Giả sử mười người lạ muốn dùng một mô hình không có tờ giấy. Số lần ấy thay đổi thế nào?
:::

::: exercise exr:f5-16-a-cold-week {level=3 kind=estimation}
Hãy lên kế hoạch cho phép thử của @fig:f5-16-one-curve-two-stories. Một nhóm hướng dương chịu một tuần lạnh làm ngừng sự lớn lên, nhóm kia thì không. Chiều cao của từng cây tản ra với độ lệch chuẩn khoảng 44 xentimét vào cuối mùa hè.

1. Cuối cùng hai nhóm khác nhau bao nhiêu, trong câu chuyện kích thước và trong câu chuyện đồng hồ, khi quãng ngừng bắt đầu vào ngày 35?
2. Sai số chuẩn của hiệu hai trung bình, mỗi trung bình từ $n$ cây, là $44 \sqrt{2/n}$ xentimét. Mỗi nhóm cần bao nhiêu cây, nếu 59 xentimét phải bằng ba sai số chuẩn?
3. Tính phần mất đi trong câu chuyện đồng hồ cho một quãng ngừng bắt đầu vào ngày 14 và vào ngày 56. Dùng các chiều cao của phiên bản `2.0`: 36,2; 60,6; 228,6 và 242,7 xentimét vào các ngày 14, 21, 56 và 63.
4. Một tuần sớm có vẻ là tốt nhất. Hãy nêu một lí do chống lại nó.
5. Bạn đo gì để một cái đồng hồ bị dừng không đánh lừa bạn?
:::

::: exercise exr:f5-16-another-pair {level=3 kind=derivation}
Đường cong Gompertz là một chữ S khác. Với chiều cao, nó là $h(t) = H \, \mathrm{e}^{-u}$ với $u = \mathrm{e}^{-c\,(t - m)}$, trong đó $c$ và $m$ là hằng số.

1. Hãy chứng tỏ $\mathrm{d}u/\mathrm{d}t = -c\,u$, rồi từ đó $\mathrm{d}h/\mathrm{d}t = c\,u\,h$.
2. Thay $u$ bằng hàm của thời gian. Đây là câu chuyện nào, kích thước hay đồng hồ?
3. Hãy chứng tỏ $u = \ln(H/h)$, và viết tốc độ thay đổi mà không có thời gian. Đây là câu chuyện nào?
4. Với $H = 275.9$ xentimét, $c = 0.0541$ mỗi ngày và $m = 27.87$ ngày, đường cong có 139,8 xentimét vào ngày 35 và 173,2 vào ngày 42. Hai câu chuyện dự báo gì sau một quãng ngừng từ ngày 35 đến ngày 42?
5. Bạn đã học được gì về các đường chữ S nói chung?
:::

::: exercise exr:f5-16-hand-over-your-own {level=3 kind=context}
Hãy lấy mô hình bạn đã vẽ trong Chương 1, Mô hình dùng để làm gì, hay một mô hình nhỏ khác của bạn.

1. Điền bảy dòng của @tbl:f5-16-sheet cho nó.
2. Chọn hai giá trị kiểm tra sao cho mỗi lỗi trong ba lỗi dễ mắc làm thay đổi ít nhất một giá trị hơn 5 phần trăm. Hãy thử.
3. Đưa tờ giấy cho một người chưa thấy mô hình. Im lặng, và viết lại mọi câu hỏi bạn nghe thấy.
4. Sửa tờ giấy. Nó được mang số phiên bản nào?
:::
