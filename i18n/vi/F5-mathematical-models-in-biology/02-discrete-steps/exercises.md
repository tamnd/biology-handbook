---
title: Bài tập
source: content/F5-mathematical-models-in-biology/02-discrete-steps/exercises.md
source_hash: "e93c75dc"
translator: agent:f5-ch02
reviewed_by: ""
---

"Quy tắc đông đúc" là @eq:f5-02-crowding. Trước khi tính, hãy nói bằng lời con số tiếp theo phải làm gì: tăng, giảm hay giữ nguyên.

::: exercise exr:f5-02-crane-books {level=1 kind=computation}
Mùa đông năm 2002 đàn Aransas có 185 con sếu. Mùa đông sau có 169 con trưởng thành và 25 con non.

1. Bao nhiêu con đã mất, và số đếm mới là bao nhiêu?
2. Tìm $b$, $d$ và $\lambda$ của bước này.
:::

::: exercise exr:f5-02-geometric-by-hand {level=1 kind=computation}
Một hòn đảo bắt đầu với 50 con ngỗng, và mỗi năm con số được nhân với 1,2. (Các con số là bịa ra.)

1. Điền số đếm của bốn năm tiếp theo.
2. Vào năm nào con số lần đầu lớn hơn hai lần lúc bắt đầu?
:::

::: exercise exr:f5-02-mean-factor {level=1 kind=data}
Bốn số đếm đầu tiên của đàn sếu, cho các mùa đông 1938 đến 1941, là 18, 22, 26 và 16.

1. Tìm hệ số của từng bước trong ba bước.
2. Lấy trung bình cộng của ba hệ số. Nó nói đàn đã tăng hay giảm?
3. Tìm hệ số mà dùng ba lần thì đi từ 18 đến 16. Con số nào trong hai con số nói đúng về đàn?
:::

::: exercise exr:f5-02-read-the-web {level=1 kind=context}
Một người bạn cho bạn xem bốn mạng nhện không có số: (a) một bậc thang dẫn tới chỗ cắt, (b) một đường xoắn ốc mở ra, (c) một đường xoắn ốc khép lại, (d) một khung kín. Với mỗi hình, hãy mô tả dãy số đếm, và nói bạn biết gì về độ dốc tại chỗ cắt.
:::

::: exercise exr:f5-02-too-many {level=1 kind=computation}
Bãi cỏ có $\lambda = 1.5$ và $K = 1000$. Sau một năm gieo dày, có 1 400 cây trên đó. Hãy dùng quy tắc đông đúc cho ba năm. Trong chuyến đi này con số có bao giờ xuống dưới 1 000 không?
:::

::: exercise exr:f5-02-hidden-assumptions {level=2 kind=context}
Một thị trấn có 40 cặp cò. Một viên chức viết: "Số cặp đã gấp 1,1 lần năm trước, nên sau 25 năm chúng ta sẽ có hơn 400 cặp."

1. Kiểm tra phép tính.
2. Nêu ba giả định trong câu đó.
3. Bạn sẽ kiểm tra giả định nào trước, và bằng số đếm nào?
:::

::: exercise exr:f5-02-colony-with-guests {level=2 kind=derivation}
Trong một tập đoàn chim, mỗi năm một phần $a$ số chim trở lại, với $0 < a < 1$, và $c$ con mới đến: $N_{t+1} = a N_t + c$.

1. Tìm điểm bất động $N^*$.
2. Chứng tỏ rằng khoảng lệch $N_t - N^*$ được nhân với đúng $a$ trong mỗi bước, từ mọi điểm xuất phát.
3. Với $a = 0.8$ và $c = 30$, sau bao nhiêu năm thì khoảng lệch 100 con xuống dưới 10?
:::

::: exercise exr:f5-02-largest-gain {level=2 kind=derivation}
Trong quy tắc đông đúc, số cây thêm vào trong một bước là $(\lambda - 1) N (1 - N/K)$. Hãy dùng đạo hàm để tìm $N$ mà ở đó số cây thêm vào là nhiều nhất, và số cây thêm ở đó. Kiểm tra cho bãi cỏ, $\lambda = 1.5$ và $K = 1000$.
:::

::: exercise exr:f5-02-harvest {level=2 kind=derivation}
Mỗi năm, sau khi các cây mới mọc lên, một người làm vườn lấy đi 80 cây khỏi bãi cỏ có $\lambda = 1.5$ và $K = 1000$.

1. Viết quy tắc mới và tìm hai điểm bất động của nó.
2. Tìm độ dốc tại mỗi điểm. Điểm nào ổn định?
3. Chuyện gì xảy ra với một bãi cỏ bắt đầu từ 150 cây? Còn nếu người làm vườn lấy 130 cây mỗi năm thì sao?
:::

::: exercise exr:f5-02-ricker-slope {level=2 kind=derivation}
Với quy tắc Ricker, $f(N) = N \lambda^{1 - N/K}$, độ dốc tại $K$ là $1 - \ln \lambda$. Hãy chứng tỏ điều này. Với $\lambda$ nào thì bãi cỏ đầy ổn định? So sánh với quy tắc đông đúc. (Đạo hàm của $\lambda^{1 - N/K}$ là $-\frac{\ln \lambda}{K} \lambda^{1 - N/K}$.)
:::

::: exercise exr:f5-02-doubling-cranes {level=2 kind=data}
Mùa đông năm 1985 có 97 con sếu, và mùa đông năm 2003 có 194 con.

1. Tìm hệ số trung bình của một năm trong 18 năm này, không dùng lôgarit của 97 hay 194.
2. Dùng nó dự báo mùa đông năm 2025. So sánh với cuộc khảo sát: 540 con, khoảng từ 483 đến 609.
3. Nêu một lí do ở đàn sếu và một lí do ở việc đếm khiến dự báo có thể trật.
:::

::: exercise exr:f5-02-forecast-years {level=2 kind=estimation}
Với $\lambda = 3.9$, một sai số nhỏ trung bình lớn lên theo hệ số khoảng 1,6 mỗi năm. Bạn gọi một dự báo là vô dụng khi nó lệch 100 cây.

1. Ước lượng dự báo còn dùng được trong bao nhiêu năm nếu số đếm sai 1 cây.
2. Bạn được thêm bao nhiêu năm nếu sai số chỉ là 0,01 cây, tính theo trung bình trên nhiều bãi cỏ?
3. Với $\lambda = 1.5$, sai số ở gần $K$ giảm một nửa mỗi năm. Ở đó đếm tốt hơn thì được gì?
:::

::: exercise exr:f5-02-test-the-cycle {level=2 kind=context}
Một cánh đồng cây một năm cho nhiều, ít, nhiều, ít trong tám năm. Một người nói: do đông đúc. Người khác nói: cứ hai năm mưa mới đến một lần.

1. Mỗi ý tưởng nói trước điều gì cho một ô đất mà bạn nhổ đi một nửa số cây con trong một năm nhiều cây?
2. Lập kế hoạch thử nghiệm với các ô đất: bao nhiêu ô, chọn thế nào, đối chứng là gì, bạn đếm gì, và trong bao lâu?
3. Kết quả nào sẽ bác bỏ ý tưởng về sự đông đúc?
:::

::: exercise exr:f5-02-two-year-values {level=3 kind=derivation}
Hãy đo quy tắc đông đúc bằng đơn vị $x = \frac{(\lambda - 1) N}{\lambda K}$.

1. Chứng tỏ rằng quy tắc trở thành $x_{t+1} = \lambda x_t (1 - x_t)$, dạng của May.
2. Một chu kì hai năm có $p = \lambda q (1 - q)$ và $q = \lambda p (1 - p)$ với $p \neq q$. Chứng tỏ rằng $p + q = \frac{\lambda + 1}{\lambda}$ và $p q = \frac{\lambda + 1}{\lambda^2}$.
3. Với $\lambda$ nào thì có hai số thực như thế? Tìm chúng cho $\lambda = 3.3$, và đổi chúng trở lại thành số cây với $K = 1000$.
:::

::: exercise exr:f5-02-draw-the-route {level=3 kind=computation}
Hãy dùng một bảng tính. Với $\lambda = 2.6, 2.7, 2.8$ và cứ thế đến $4.0$, chạy quy tắc đông đúc trong 200 năm từ 100 cây với $K = 1000$, và chấm 50 con số cuối của mỗi lần chạy phía trên $\lambda$ của nó.

1. Mô tả bức tranh từ trái sang phải.
2. Chia bước mịn hơn giữa 3,4 và 3,6. Bạn thấy bốn giá trị lần đầu ở đâu?
:::
