---
title: Lời giải
source: content/F5-mathematical-models-in-biology/02-discrete-steps/solutions.md
source_hash: "bc48c0b2"
translator: agent:f5-ch02
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f5-02-ready
1. $100 \times 2 \times 2 \times 2 = 800$, tức hệ số $2^3 = 8$.
2. $160 - 8 + 30 = 182$. Phần thêm là 22 trên 160, nên $22/160 = 0.14$, khoảng 14 phần trăm.
3. Biến trạng thái thay đổi trong khi mô hình chạy, và bạn theo dõi nó. Tham số là một số mà mô hình giữ cố định trong một lần chạy.
4. Đó là một giả định. Hãy viết nó ra để người khác kiểm tra được.
5. Độ dốc của đồ thị ở đó: đồ thị đi lên hay đi xuống dốc bao nhiêu tại điểm ấy.
:::

## Tự kiểm

::: answer chk:f5-02-next-year
$180 - 19 + 15 = 176$ con sếu. Tính trên mỗi con $b = 15/180 = 0.083$ và $d = 19/180 = 0.106$. Số mất đi nhiều hơn số đến, nên đàn giảm.
:::

::: answer chk:f5-02-name-the-parts
Tham số là $b$ và $d$, biến trạng thái là $N$. Chữ $t+1$ là một nhãn tên: số đếm sau $N_t$ một bước.
:::

::: answer chk:f5-02-which-lambda
$0.9^2 \times 100 = 81$, rồi 100, và $1.1^2 \times 100 = 121$.
:::

::: answer chk:f5-02-next-crowded-year
Phần chỗ trống là $1 - 0.392 = 0.608$. Số cây thêm là $0.5 \times 392 \times 0.608 = 119$. Năm 5 có $392 + 119 = 511$ cây.
:::

::: answer chk:f5-02-read-the-diagonal
Trên đường chéo, năm sau có cùng số cây với năm nay. Nơi đường cong chạy dưới nó, năm sau có ít cây hơn, nên con số giảm.
:::

::: answer chk:f5-02-find-the-fixed-points
$N^* = 0.8 N^* + 30$ cho $0.2 N^* = 30$ và $N^* = 150$. Ở 150 con, tập đoàn mất một phần năm, tức 30 con, và đúng 30 con đến.
:::

::: answer chk:f5-02-stable-or-not
Đồ thị là một đường thẳng có độ dốc 0,8. Độ lớn nhỏ hơn 1, nên 150 ổn định. Độ dốc lớn hơn không, nên chuyến đi là một bậc thang.
:::

::: answer chk:f5-02-gap-after-frost
Độ dốc tại $K$ là $2 - 2.2 = -0.2$. Sau một năm khoảng lệch vào khoảng $-0.2 \times (-10) = +2$, và sau hai năm khoảng $-0.4$. Chính quy tắc cho $+1.9$ và $-0.4$.
:::

::: answer chk:f5-02-chaos-or-chance
Hai máy tính làm tròn khác nhau, hoặc một sinh viên đã làm tròn một con số giữa đường. Một khác biệt ở chữ số thứ mười là một điểm xuất phát thứ hai, và hỗn loạn phóng to nó.
:::

::: answer chk:f5-02-second-beetle-step
Nhộng: $0.80 \times 37 = 30$. Con trưởng thành: $3 \times e^{-0.35 \times 50} + 0.04 \times 50 = 2$. Năm mươi con trưởng thành gần như không để lại nhộng nào.
:::

::: answer chk:f5-02-why-hold-by-hand
Bàn tay đặt một tham số và để phần còn lại nguyên như cũ, nên khác biệt giữa các lọ đến từ tham số đó. Không có nó, quy tắc chỉ được thử ở một mức điều chỉnh.
:::

::: answer chk:f5-02-choose-the-step
Hoa anh túc: một năm. Cây sồi: mười năm, từ lần đếm này đến lần đếm sau. Nấm men là trường hợp kém nhất, vì các tế bào không phân chia cùng nhau.
:::

::: answer chk:f5-02-recall
1. Một quy tắc cho trạng thái sau một bước từ trạng thái trước bước đó. Nó còn cần một giá trị đầu.
2. Hệ số nhân của một bước: một, cộng số con non tính trên mỗi con, trừ số mất đi tính trên mỗi con.
3. $N_t = \lambda^t N_0$.
4. Mức tăng trên mỗi cây giảm theo đường thẳng với số cây và bằng không ở $K$.
5. Một số mà quy tắc biến thành chính nó. Trong quy tắc đông đúc đó là 0 và $K$.
6. Đẩy. Độ lớn 1,3 lớn hơn 1, và dấu âm cho đường xoắn ốc.
7. $2^{10} = 1024$, khoảng một nghìn lần.
8. Một phát biểu mà mô hình coi là đúng. Hãy viết nó ra để người khác kiểm tra được.
:::

## Bài toán

::: solution exr:f5-02-crane-books
Những con trưởng thành của mùa đông sau là những con đã trở về. Vậy $185 - 169 = 16$ con đã mất, và số đếm mới là $169 + 25 = 194$. Tính trên mỗi con, $b = 25/185$ và $d = 16/185$. Để kiểm tra, $\lambda = 194/185$ cũng ra như vậy.
:::

::: answer exr:f5-02-crane-books
Mất 16 con, còn 194 con; $b = 0.135$, $d = 0.086$, $\lambda = 1.049$.
:::

::: solution exr:f5-02-geometric-by-hand
Mỗi lần nhân với 1,2. Hai lần lúc bắt đầu là 100, và năm thứ tư là năm đầu tiên vượt số đó. Kiểm tra: $1.2^4 = 2.07$.
:::

::: answer exr:f5-02-geometric-by-hand
60; 72; 86,4; 103,7; vào năm thứ tư.
:::

::: solution exr:f5-02-mean-factor
Các hệ số là $22/18 = 1.222$, $26/22 = 1.182$ và $16/26 = 0.615$. Trung bình cộng của chúng là $3.019/3 = 1.006$, nói rằng đàn đã tăng một chút. Nhưng đàn đã giảm, từ 18 xuống 16. Các hệ số thì nhân với nhau, nên hãy tìm $\lambda$ có $\lambda^3 = 16/18$. Nó là $(16/18)^{1/3} = 0.961$, tức trung bình nhân.
:::

::: answer exr:f5-02-mean-factor
1,222; 1,182; 0,615; trung bình cộng 1,006, nói sai; trung bình nhân 0,961, nói đúng.
:::

::: solution exr:f5-02-read-the-web
(a) Các số đếm tăng hoặc giảm về phía điểm bất động và không vượt qua nó. (b) Chúng nhảy từ bên này sang bên kia, mỗi lần một xa hơn. (c) Chúng nhảy từ bên này sang bên kia và đến gần hơn. (d) Chúng lặp lại hai giá trị. Cái khung không cho bạn biết điều gì chắc chắn về độ dốc tại chỗ cắt.
:::

::: answer exr:f5-02-read-the-web
(a) độ dốc giữa 0 và 1; (b) dưới $-1$; (c) giữa $-1$ và 0; (d) chu kì hai năm, không biết độ dốc.
:::

::: solution exr:f5-02-too-many
Năm 1: $1400 + 0.5 \times 1400 \times (1 - 1.4) = 1400 - 280 = 1120$. Năm 2: $1120 + 0.5 \times 1120 \times (-0.12) = 1052.8$. Năm 3: $1052.8 - 0.5 \times 1052.8 \times 0.0528 = 1025.0$. Độ dốc tại $K$ là $+0.5$, nên ở gần $K$ chuyến đi ở lại phía của nó.
:::

::: answer exr:f5-02-too-many
1 120, rồi 1 053, rồi 1 025. Không.
:::

::: solution exr:f5-02-hidden-assumptions
$1.1^{25} = 10.83$, và $40 \times 10.83 = 433$, nên phép tính đúng. Câu đó giả định rằng một năm đại diện cho mọi năm, rằng sự đông đúc không gây thiệt hại gì cho đến gấp mười lần con số này, và rằng không có con cò nào đến từ thị trấn khác. Trước hết hãy kiểm tra xem 40 cặp ấy có tăng nhờ con của chính chúng không: đeo vòng cho cò con và đếm xem bao nhiêu trong số các cặp mới sinh ra ở đây.
:::

::: answer exr:f5-02-hidden-assumptions
433 cặp; hệ số cố định, không đông đúc, không có con nào từ ngoài vào.
:::

::: solution exr:f5-02-colony-with-guests
$N^* = a N^* + c$ cho $N^* = c/(1 - a)$. Lấy quy tắc trừ đi phương trình của điểm bất động: $N_{t+1} - N^* = a N_t + c - a N^* - c = a (N_t - N^*)$. Điều này đúng từ mọi điểm xuất phát. Với $a = 0.8$, khoảng lệch sau $t$ năm là $100 \times 0.8^t$. Sau 10 năm nó là 10,7, sau 11 năm là 8,6.
:::

::: answer exr:f5-02-colony-with-guests
$N^* = c/(1-a)$; 11 năm.
:::

::: solution exr:f5-02-largest-gain
Viết số cây thêm là $(\lambda - 1)(N - N^2/K)$. Đạo hàm của nó là $(\lambda - 1)(1 - 2N/K)$, bằng không ở $N = K/2$. Ở đó đạo hàm đi từ dương qua không sang âm, nên đây là đỉnh. Số cây thêm ở đó là $(\lambda - 1) \times \frac{K}{2} \times \frac12 = (\lambda - 1) K/4$. Với bãi cỏ: ở 500 cây, $0.5 \times 1000/4 = 125$.
:::

::: answer exr:f5-02-largest-gain
Ở $N = K/2$; số cây thêm là $(\lambda - 1) K/4$, ở đây là 125 cây.
:::

::: solution exr:f5-02-harvest
Quy tắc là $f(N) = N + 0.5 N (1 - N/1000) - 80$. Tại điểm bất động $0.5 N (1 - N/1000) = 80$, nên $N^2 - 1000 N + 160\,000 = 0$, và $N = 500 \pm 300$: 200 và 800. Độ dốc là $f'(N) = 1.5 - N/1000$. Nó là 1,3 tại 200, không ổn định, và 0,7 tại 800, ổn định. Từ 150 cây chuyến đi đi xuống: 134, 112, 81, 39, rồi bãi cỏ trống. Nếu lấy 130 cây thì không có điểm bất động, vì số cây thêm nhiều nhất là 125. Bãi cỏ mất đi từ mọi điểm xuất phát.
:::

::: answer exr:f5-02-harvest
200, không ổn định (độ dốc 1,3), và 800, ổn định (độ dốc 0,7). Từ 150 nó lụi tàn; khi lấy 130 cây nó lụi tàn từ mọi điểm xuất phát.
:::

::: solution exr:f5-02-ricker-slope
Theo quy tắc đạo hàm của tích, $f'(N) = \lambda^{1 - N/K} - N \frac{\ln \lambda}{K} \lambda^{1 - N/K}$. Tại $N = K$ luỹ thừa là $\lambda^0 = 1$, nên $f'(K) = 1 - \ln \lambda$. Độ lớn nhỏ hơn 1 khi $0 < \ln \lambda < 2$, tức khi $1 < \lambda < e^2 = 7.39$. Quy tắc đông đúc chỉ cho phép $\lambda < 3$. Ranh giới nằm ở đâu là tuỳ vào dạng của tác động đông đúc.
:::

::: answer exr:f5-02-ricker-slope
Ổn định khi $1 < \lambda < 7.39$.
:::

::: solution exr:f5-02-doubling-cranes
194 là hai lần 97, nên $\lambda^{18} = 2$ và $\lambda = 2^{1/18} = 1.039$. Từ 2003 đến 2025 là 22 năm: $194 \times 2^{22/18} = 453$ con. Số đó nằm dưới khoảng của cuộc khảo sát. Ở đàn sếu: khả năng bị mất và khả năng có con non có thể thay đổi. Ở việc đếm: cuộc khảo sát cộng thêm một ước lượng về những con không ai nhìn thấy.
:::

::: answer exr:f5-02-doubling-cranes
1,039; 453 con, dưới khoảng đó.
:::

::: solution exr:f5-02-forecast-years
Hãy tìm $t$ có $1.6^t = 100$: $t = \ln 100 / \ln 1.6 = 9.8$, khoảng 10 năm. Một sai số 0,01 phải lớn lên 10 000 lần: $t = \ln 10\,000 / \ln 1.6 = 19.6$. Vậy đếm tốt hơn một trăm lần thì được thêm khoảng 10 năm. Với $\lambda = 1.5$ sai số tự co lại.
:::

::: answer exr:f5-02-forecast-years
Khoảng 10 năm; thêm khoảng 10 năm; về lâu dài không được gì.
:::

::: solution exr:f5-02-test-the-cycle
Sự đông đúc: các ô bị tỉa có ít cây ra hoa hơn trong năm nay, những cây đó có nhiều chỗ hơn, và năm sau một ô như thế có nhiều cây hơn các ô bên cạnh. Mưa: ô bị tỉa và ô đầy đều đi theo thời tiết. Kế hoạch: 20 ô, tỉa mười ô và để nguyên mười ô, chọn bằng rút thăm. Đếm cây ra hoa của mỗi ô mỗi năm trong ít nhất bốn năm. Ý tưởng về sự đông đúc bị bác bỏ nếu ô bị tỉa và ô đầy cùng lên cùng xuống, không khác nhau trong năm sau khi tỉa.
:::

::: answer exr:f5-02-test-the-cycle
Việc tỉa chỉ làm lệch chu kì nếu sự đông đúc tạo ra nó. Đối chứng là các ô không bị tỉa.
:::

::: hint exr:f5-02-two-year-values
Ở phần 2, hãy lấy phương trình này trừ phương trình kia rồi chia cho $p - q$, một số khác không. Sau đó cộng hai phương trình và dùng $p^2 + q^2 = (p+q)^2 - 2pq$. Ở phần 3, $p$ và $q$ là nghiệm của $x^2 - (p+q) x + pq = 0$; hãy nhìn vào biểu thức dưới dấu căn.
:::

::: answer exr:f5-02-two-year-values
Thực và khác nhau khi $(\lambda + 1)(\lambda - 3) > 0$, tức khi $\lambda > 3$. Với 3,3: $x = 0.479$ và $0.824$, tức 688 và 1 182 cây.
:::

::: hint exr:f5-02-draw-the-route
Đặt $\lambda$ vào hàng đầu và cho mỗi cột là một lần chạy. Ở gần các ranh giới, 200 năm có thể quá ngắn; hãy chạy lâu hơn và xem bức tranh có thay đổi không.
:::

::: answer exr:f5-02-draw-the-route
Một nhánh đến 3, hai nhánh đến khoảng 3,45, rồi bốn, tám và một đám mây từ khoảng 3,57, trong đó có những khe hẹp.
:::
