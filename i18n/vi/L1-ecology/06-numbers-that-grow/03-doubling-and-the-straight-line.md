---
title: Nhân đôi và đường thẳng
source: content/L1-ecology/06-numbers-that-grow/03-doubling-and-the-straight-line.md
source_hash: "ac67fa42"
translator: agent:l1-ch06
reviewed_by: ""
---

Hãy ngồi cạnh cái cốc trên bệ cửa sổ trọn một ngày. Không có giây phút nào mà "phần thêm của ngày" xuất hiện. Một cánh con tách ra ở đây lúc chín giờ, một cánh khác ở kia lúc hai giờ mười lăm. Trong một cái ao có một triệu cánh bèo, cánh mới hiện ra liên tục, và con số dâng lên như nước chảy vào bồn.

Với sự tăng trơn tru như vậy, chúng ta hỏi con số đang tăng nhanh đến đâu ngay lúc này: thêm bao nhiêu cánh mỗi ngày, với những cây đang có. Chúng ta viết tốc độ ấy là $\mathrm{d}N/\mathrm{d}t$, trong đó $t$ là thời gian. Hãy đọc nó như một từ duy nhất, "tốc độ của $N$". Khi đó quy tắc mà ta tìm thấy trong cốc nói: tốc độ ấy bằng tốc độ trên mỗi cá thể nhân với số cá thể.

::: model mod:l1-06-constant-rate (Tăng với tốc độ không đổi trên mỗi cá thể) {lean="none: a model of life science; its solution is a standard fact of calculus"}
Mỗi cá thể góp thêm vào quần thể với cùng một tốc độ trên mỗi cá thể $r$, ở mọi lúc và ở mọi mật độ:
$$ \frac{\mathrm{d}N}{\mathrm{d}t} = r N. $$ {#eq:l1-06-speed}
Nếu ở thời điểm 0 có $N_0$ cá thể, thì sau thời gian $t$ có
$$ N(t) = N_0\, e^{r t}. $$ {#eq:l1-06-exp}
Mô hình bỏ qua sự đông đúc, mùa, tuổi, may rủi và hai cửa bên.
:::

Đây là [[exponential-growth>|tăng trưởng theo hàm mũ]], kiểu tăng mà Tập F1 đã vẽ cho vi khuẩn. Tập F5 cho thấy công thức thứ hai được suy ra từ công thức thứ nhất như thế nào. Ở đây một cái bảng cho thấy chữ $e$ làm gì.

## Từ những bậc thang đến một con dốc trơn

Hãy lấy 10 cánh bèo với tốc độ 0,262 mỗi ngày. Trước hết, giả sử mọi cánh mới của một ngày đều xuất hiện vào cuối ngày. Khi đó số đếm sau một ngày là $10 \times 1.262 = 12.6$. Kế đó hãy cho một nửa số cánh mới xuất hiện vào buổi trưa. Lúc trưa có $10 \times 1.131$ cánh, và buổi chiều tất cả những cánh này đều tăng, nên ngày kết thúc với $10 \times 1.131 \times 1.131 = 12.8$. Hãy làm các bước nhỏ hơn nữa, và mỗi bước lại tác động lên những gì bước trước để lại.

| Số bước trong một ngày | Hệ số tăng của một bước | Hệ số của cả ngày | Số cánh sau một ngày |
| --- | --- | --- | --- |
| 1 | 1,262 | 1,262 | 12,6 |
| 2 | 1,131 | 1,279 | 12,8 |
| 4 | 1,0655 | 1,289 | 12,9 |
| 24 | 1,0109 | 1,298 | 13,0 |
| trơn | | $e^{0.262} = 1.300$ | 13,0 |

Các hệ số nhích dần lên và dừng ở 1,300. Giới hạn ấy là giá trị mà $e^{r t}$ cho trong một ngày. Vậy cái cốc của mục đầu, tăng 1,30 lần mỗi ngày, có tốc độ 0,262 mỗi ngày ở từng thời điểm. Phần thêm của cả ngày, 0,30, lớn hơn một chút, vì nó đếm cả những cánh con của các cánh con sinh ra trong cùng ngày. Từ đây trở đi, $r$ là tốc độ ở từng thời điểm. Khi $r$ nhỏ, như ở đàn sếu, hai giá trị hầu như không khác nhau.

::: example ex:l1-06-rate-from-two-counts (Một tốc độ từ hai lần đếm)
Hai số đếm và khoảng thời gian giữa chúng cho ta $r$. Từ @eq:l1-06-exp, $e^{r t} = N/N_0$, nên $r$ là logarit tự nhiên của tỉ số, chia cho thời gian. Cái cốc đi từ 10 đến 62 cánh trong 7 ngày. Tỉ số là 6,2, và $\ln 6.2 = 1.82$. Vậy $r = \frac{1.82}{\qty{7}{d}} = \qty{0.26}{d^{-1}}$.

Bây giờ đến đàn sếu: từ 15 con mùa đông năm 1941 đến 220 con mùa đông năm 2005 là tỉ số 14,7 trong 64 năm, và $\ln 14.7 = 2.69$. Vậy $r = \frac{2.69}{\qty{64}{a}} = \qty{0.042}{a^{-1}}$, trong đó a là kí hiệu của năm.

Một phép kiểm tra ở trường hợp giới hạn: nếu hai số đếm bằng nhau, tỉ số là 1, logarit của nó là 0, và $r$ bằng 0.
:::

## Thời gian nhân đôi

Mất bao lâu để con số tăng gấp đôi? Khi đó tỉ số là 2, và $\ln 2 = 0.69$. Vậy [[doubling-time>|thời gian nhân đôi]] là

$$ t_\mathrm{d} = \frac{\ln 2}{r} \approx \frac{0.69}{r}. $$ {#eq:l1-06-doubling}

Con số $N_0$ đã biến mất khỏi công thức. Mười cánh bèo cần bao lâu để thành hai mươi thì mười triệu cánh cũng cần bấy lâu để thành hai mươi triệu. Với cái cốc, 0,69 chia cho 0,262 mỗi ngày cho 2,6 ngày. Với đàn sếu, 0,69 chia cho 0,042 mỗi năm cho khoảng 16 đến 17 năm.

Bây giờ bạn có thể trả lời câu hỏi thứ nhất trong phần tiên đoán. Thảm bèo phủ kín ao vào ngày 30 và nhân đôi cứ sau ba ngày, nên hãy đi ngược lại và chia đôi. Ngày 27 nó phủ một nửa, ngày 24 một phần tư, ngày 21 một phần tám. Lùi lại sáu lần chia đôi, vào ngày 12, nó là 1/64. Một phần trăm nằm trước đó một chút, vào ngày 10. Trong một phần ba tháng, thảm bèo nhỏ hơn một phần trăm của ao. Câu "nó mới phủ vài phần trăm" nghe như còn nhiều thời gian, mà chỉ còn bốn hay năm lần nhân đôi nữa là đến toàn bộ.

## Một đường thẳng trên trục thích hợp

@fig:l1-06-crane-log vẽ các số đếm sếu hai lần. Trên một trục thông thường, các nấc bằng nhau nghĩa là cộng thêm những lượng bằng nhau. Những mùa đông đầu nằm bẹp ở đáy, và đường cong có vẻ thức dậy vào khoảng năm 1980.

Ô (b) có cùng những chấm ấy trên một trục mà các nấc bằng nhau nghĩa là nhân với những hệ số bằng nhau. Từ 10 đến 20 xa bằng từ 100 đến 200. Trên một trục như thế, sự tăng với tốc độ không đổi là một đường thẳng, vì mỗi năm nhân với cùng một hệ số và do đó leo lên cùng một nấc. Độ dốc của đường thẳng là tốc độ ấy.

::: figure fig:l1-06-crane-log {fig=l1-06-crane-log width=1 alt="Hai đồ thị của số sếu theo mùa đông từ 1938 đến 2024. Ô a, một trục thông thường từ 0 đến 800: các chấm nằm gần đáy cho đến khoảng năm 1970 rồi leo lên 220 vào năm 2005; tám vòng tròn có thanh dọc, từ 2015 đến 2024, nằm giữa 460 và 560. Ô b, một trục có các nấc bằng nhau cho 10, 100 và 1 000: cùng những chấm ấy rải quanh một đường thẳng đi từ khoảng 16 lên trên 200 vào năm 2005, và phần đứt nét của nó đi tiếp đến khoảng 450 vào năm 2024. Các vòng tròn nằm trên hoặc phía trên phần đứt nét."}
Đàn sếu trên hai loại trục. Các chấm là số đếm cao nhất của từng mùa đông từ 1938 đến 2005 [@prrip2007]. Các vòng tròn là ước lượng từ những chuyến bay trên khu vực chính trong tám mùa đông từ năm 2015 trở đi, với khoảng tin cậy 95 phần trăm [@butler2025]. Đường thẳng ở (b) chỉ được khớp với logarit của các chấm. Phần đứt nét của nó đi ra ngoài các chấm.
:::

::: example ex:l1-06-read-the-crane-line (Đọc đường thẳng)
*Các trục.* Mùa đông nằm dọc theo đáy. Trục đứng của ô (b) là trục nhân: 10, 20, 50, 100.

*Đường thẳng.* Đó là đường thẳng nằm gần nhất với logarit của 68 số đếm. Độ dốc của nó là 0,039 mỗi năm, nên thời gian nhân đôi là $0.69/0.039 = 17.7$ năm. Từ hai số đếm chúng ta được 0,042. Đường thẳng dùng mọi số đếm, nên không mùa đông bất thường nào quyết định được nó.

*Kiểu biến động.* Các chấm nằm trên đường thẳng trong vài năm rồi nằm dưới nó, thành những đợt sóng chậm. Bản kế hoạch phục hồi loài ghi nhận những lần lên xuống cách nhau khoảng mười năm và không nêu được nguyên nhân chắc chắn [@cwsusfws2005].

*Nghi ngờ.* Chỗ cong lên ban đầu của ô (a) là do cái trục. Không có gì mới bắt đầu năm 1980. Đàn tăng khoảng 4 phần trăm một năm cả trước lẫn sau đó.
:::

Điều này cũng trả lời câu hỏi thứ hai. Một năm điển hình đem lại khoảng 4 phần trăm. Như thế là chưa đến một con chim mỗi năm khi đàn có 15 con, và khoảng chín con khi đàn có 220 con.

Đường thẳng chứng tỏ được đến đâu? Nó nói rằng một tốc độ không đổi mô tả tốt các số đếm trong những năm này. Nó không nói vì sao tốc độ lại như thế, và ở @sec:the-ledger-of-a-crane-flock chúng ta đã thấy cả số sinh lẫn số chết đều thay đổi bên dưới cùng một độ dốc. Điều gì sẽ cho thấy mô hình sai? Đó là khi các chấm lệch khỏi đường thẳng về một phía và ở lại phía đó. Sự tăng chậm lại tạo ra một chỗ cong như vậy, và đến một lúc nào đó nó phải xảy ra.

::: check chk:l1-06-equal-factors
Trên trục của ô (b), nấc từ 20 đến 40 con sếu có một chiều cao nào đó. Nấc nào khác có cùng chiều cao: 40 đến 60, 40 đến 80, hay 100 đến 120?
:::

::: check chk:l1-06-doubling-of-a-city
Một quần thể có $r = 0.02$ mỗi năm. Nó cần bao lâu để tăng gấp đôi? Bao lâu để lớn gấp tám lần?
:::

::: check chk:l1-06-same-line-two-stories
Hai quần thể đều có $r = 0.04$ mỗi năm trong ba mươi năm. Ở một quần thể, số sinh và số chết trên mỗi cá thể cao gấp mười lần ở quần thể kia. Bạn có thể phân biệt chúng từ đường thẳng không? Bạn sẽ đếm cái gì?
:::
