---
title: Bài tập
source: content/F5-mathematical-models-in-biology/14-fitting/exercises.md
source_hash: "c072d29d"
translator: agent:f5-ch14
reviewed_by: ""
---

"Quy luật" là @eq:f5-14-rate. Trước khi tính, hãy nói bằng lời bạn trông đợi điều gì. Để có khoảng 95 phần trăm, hãy giữ mọi giá trị có $\ln L$ thấp hơn đỉnh nhiều nhất 1,92, hoặc có độ lệch cao hơn đáy nhiều nhất $3.84\,\sigma^2$.

::: exercise exr:f5-14-misfit-by-hand {level=1 kind=computation}
Một enzyme tự đặt ra cho các tốc độ 17, 42 và 58 ở các lượng đường 5, 20 và 60. Sinh viên D đề nghị tốc độ cao nhất 80 và điểm nửa 20.

1. Tìm ba tốc độ của quy luật và ba phần dư.
2. Tìm độ lệch.
3. Một cặp thứ hai có độ lệch 14. Bạn giữ cặp nào?
:::

::: exercise exr:f5-14-snail {level=1 kind=computation}
Một con ốc sên bò dọc theo một cây thước. Sau 1, 2 và 3 phút, nó ở 2,1, 3,9 và 6,3 cm (số tự đặt ra). Mô hình nói: quãng đường = tốc độ nhân thời gian.

1. Tìm tốc độ tốt nhất bằng công thức của @eq:f5-14-best-top. Ở đây thời gian đóng vai $h$.
2. Tìm ba phần dư. Chúng cộng lại có bằng không không?
:::

::: exercise exr:f5-14-read-the-report {level=1 kind=context}
Một báo cáo viết: "Mô hình được khớp với dữ liệu và cho $K_\mathrm{M} = 18.32$. Đường cong đi sát mọi điểm, vậy cơ chế là đúng." Nêu ba thứ còn thiếu, và một câu sai.
:::

::: exercise exr:f5-14-second-row {level=1 kind=data}
Hàng thứ hai trong bảng của Student chứa các số đếm tế bào nấm men sau: 3, 3, 2, 4, 2, 5, 4, 2, 8, 6, 3, 6, 6, 10, 8, 3, 5, 6, 4, 4 [@student1907].

1. Tìm trung bình hợp lí nhất cho hàng này.
2. Biên của khoảng nằm cách giá trị tốt nhất chừng $1.96\sqrt{\mu/n}$, với $n$ ô. Tìm khoảng. Nó có chứa số 4,68 của cả bảng không?
:::

::: exercise exr:f5-14-how-many-squares {level=1 kind=estimation}
Bạn trông đợi khoảng 5 tế bào nấm men trong một ô và muốn biết trung bình với sai lệch 0,1 về mỗi phía. Dùng biên của bài trước. Bạn cần khoảng bao nhiêu ô, và phải đếm bao nhiêu tế bào?
:::

::: exercise exr:f5-14-seeds {level=2 kind=derivation}
Trong $n$ hạt giống, $k$ hạt nảy mầm. Mỗi hạt nảy mầm với xác suất $p$, độc lập với các hạt khác. Xác suất của một thứ tự cho trước là $p^k(1-p)^{n-k}$.

1. Viết $\ln L$ thành một hàm của $p$ rồi tìm $p$ làm nó lớn nhất.
2. Với 14 trong 20 hạt, $p = 0.5$ có nằm trong khoảng 95 phần trăm không? Còn $p = 0.4$?
:::

::: exercise exr:f5-14-second-series {level=2 kind=data}
Với thí nghiệm 2 của năm 1913, bảy ống sau khi bỏ ống đặc nhất, tốc độ cao nhất tốt nhất và độ lệch ứng với vài điểm nửa là:

| $K_\mathrm{M}$ | 12 | 14 | 15 | 16 | 18 | 20 | 21 | 22 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $V_\mathrm{max}$ tốt nhất | 74,6 | 76,6 | 77,6 | 78,5 | 80,2 | 81,8 | 82,6 | 83,4 | 84,8 |
| Độ lệch | 103,1 | 50,6 | 34,6 | 24,2 | 17,3 | 25,2 | 33,6 | 44,6 | 72,8 |

1. Độ lệch nhỏ nhất là 17,2. Tìm $\sigma^2$.
2. Vạch chắn cho khoảng 95 phần trăm nằm ở đâu? Đọc khoảng từ bảng.
3. Tốc độ cao nhất gấp đôi của thí nghiệm 1, và $\sigma$ lớn gần gấp ba. Điều này gợi ý gì về những sai số "lớn như nhau"?
:::

::: exercise exr:f5-14-five-tubes {level=2 kind=context}
Bạn được đo năm ống của một enzyme mới. Một bài báo cũ đặt điểm nửa của nó gần \qty{50}{mmol/L}, không kèm khoảng. Hãy chọn năm lượng đường. Với mỗi lượng, nói nó ở đó để làm gì. Bạn làm gì nếu kết quả đầu tiên nói điểm nửa là 200?
:::

::: exercise exr:f5-14-colonies-back {level=2 kind=computation}
Nhiều khuẩn lạc khởi đầu với 20 tế bào mỗi cái. Sau 4 ngày, trung bình của chúng là 29,8 và phương sai là 73. Tìm $b$ và $d$ mỗi ngày.
:::

::: exercise exr:f5-14-glow {level=2 kind=derivation}
Một tế bào bắt đầu tạo ra một protein phát sáng với tốc độ $k$ và mất nó với tốc độ $g$. Số phân tử là $n = (k/g)(1 - e^{-gt})$. Bạn chỉ thấy ánh sáng $y = c\,n$, và không ai biết ánh sáng $c$ của một phân tử.

1. Nhân đôi $k$ và chia đôi $c$. Điều gì xảy ra với $y$ ở mỗi thời điểm?
2. Trong $c$, $k$, $g$ và $c\,k$, cái nào nhận dạng được từ ánh sáng theo thời gian?
3. Nêu một phép đo nữa tách được phần còn lại.
:::

::: exercise exr:f5-14-culture-logs {level=2 kind=context}
Một mẻ nuôi đang lớn được đếm ba lần: 100, 1 000 và 10 000 tế bào. Mỗi số đếm có thể sai khoảng 10 phần trăm. Sinh viên E khớp đường cong mũ với các số đếm bằng bình phương tối thiểu. Sinh viên F khớp một đường thẳng với logarit của chúng.

1. Với sinh viên E, một phần dư thường gặp ở mỗi điểm lớn bao nhiêu? Điểm nào quyết định phép khớp?
2. Vì sao cách của F tốt hơn ở đây, dù với enzyme thì đường thẳng làm mọi thứ tệ đi?
:::

::: exercise exr:f5-14-one-crane-winter {level=2 kind=data}
Ở Aransas, người ta đếm được 183 con sếu vào mùa đông 1998 và 188 con vào mùa đông kế tiếp, trong đó có 17 con non màu nâu [@cwsfws2005].

1. Tìm số con đã mất, và $b$ cùng $d$ trên mỗi con cho bước này.
2. Bạn sẽ biết gì về $b$ và $d$ nếu không ai ghi lại màu lông?
:::

::: exercise exr:f5-14-blocked-gene {level=2 kind=estimation}
Một tế bào giữ đều 500 bản của một protein. Bạn chặn việc tạo ra nó, và sau 20 phút còn 250 bản. Hãy ước lượng tốc độ mất $g$ và tốc độ tạo ra $k$ trước khi chặn. Bạn đã giả định gì về việc chặn?
:::

::: exercise exr:f5-14-two-tubes {level=3 kind=derivation}
Với hai ống, quy luật chạy qua đúng cả hai điểm.

1. Chứng tỏ rằng $K_\mathrm{M} = (v_2 - v_1)/(v_1/s_1 - v_2/s_2)$.
2. Dùng hai ống loãng nhất, 8,66 ở 5,2 và 14,66 ở 10,4. Rồi làm tốc độ thứ nhất nhỏ đi một phần dư thường gặp, 0,67. Rồi làm thêm tốc độ thứ hai lớn lên 0,67.
3. Khi nào công thức không cho đáp số dương? Khi đó hai điểm trông ra sao?
:::

::: exercise exr:f5-14-pool {level=3 kind=derivation}
Ba thí nghiệm cho các điểm nửa 17,9, 17,8 và 20,6, với sai số chuẩn 1,0, 1,35 và 3,4. Giả sử chúng theo phân phối chuẩn, độc lập và có chung một điểm nửa thật $K$. Hãy viết độ lệch thành tổng các phần dư bình phương, mỗi cái chia cho bình phương sai số chuẩn của nó. Tìm $K$ có độ lệch nhỏ nhất và sai số chuẩn của nó. Thí nghiệm nào quyết định?
:::
