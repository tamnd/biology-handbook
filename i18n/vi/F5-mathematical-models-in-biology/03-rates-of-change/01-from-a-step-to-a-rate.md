---
title: Từ bước tới tốc độ
source: content/F5-mathematical-models-in-biology/03-rates-of-change/01-from-a-step-to-a-rate.md
source_hash: "5534dee6"
translator: agent:f5-ch03
reviewed_by: ""
---

Lục bình, còn gọi là bèo tây (*Pontederia crassipes*), trôi trên ao hồ và kênh rạch chảy chậm khắp các xứ ấm, lá tròn bóng, hoa tím nhạt. Một nhánh bên vươn trên mặt nước, mọc lá và rễ của riêng nó, và thành một cây mới. Một bài tổng quan cho biết một đám lục bình cần bảy ngày để nhân đôi khi nước giàu chất dinh dưỡng và ấm [@harun2021]. Hãy hình dung bạn chèo xuồng ngang qua một đám 100 cây.

Theo cách của Chương 2, ta sẽ chọn một bước, chẳng hạn một tuần, rồi viết một quy tắc đưa ta từ lần thăm này tới lần thăm sau. Cách ấy hợp với một loài bọ mỗi năm đẻ một lứa. Nhưng ở đây một nhánh bén rễ sáng thứ ba, một nhánh khác bén rễ trong đêm rạng ngày thứ năm. Cái tuần kia là của cuốn sổ của bạn, không phải của đám lục bình. Điều gì xảy ra khi bước nhỏ dần?

## Vẫn đám lục bình ấy, với những bước nhỏ hơn

[[doubling-time|Thời gian nhân đôi]] bảy ngày ứng với tốc độ tăng trưởng bằng $\ln 2$ chia cho bảy ngày, như Tập F1 đã chỉ ra: 0,693 chia 7 ngày, khoảng 0,1 mỗi ngày. Nói bằng lời: mỗi ngày, mỗi cây trung bình tạo ra một phần mười cây mới.

Bây giờ hãy lập một quy tắc theo bước. Trong hai ngày, mỗi cây tạo ra $0.1 \times 2 = 0.2$ cây mới, nên mỗi bước nhân đám lục bình lên 1,2 lần. Bạn hãy tự điền hàng này cho mười ngày:

| Ngày | 0 | 2 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|
| Cây mới trong bước vừa rồi | | 20 | 24 | 28,8 | 34,6 | 41,5 |
| Số cây | 100 | 120 | 144 | 172,8 | 207,4 | 248,8 |

Mỗi bước, quy tắc này phạm một lỗi nhỏ. Những cây mọc ra ngay buổi sáng đầu tiên phải đợi tới đầu bước sau mới được đẻ nhánh. Vậy bước ngắn hơn phải cho thêm vài cây, và đúng là như thế.

| Bước, tính bằng ngày | Số bước trong mười ngày | Mỗi bước nhân lên | Số cây sau mười ngày |
|---|---|---|---|
| 10 | 1 | 2 | 200 |
| 5 | 2 | 1,5 | 225 |
| 2 | 5 | 1,2 | 248,8 |
| 1 | 10 | 1,1 | 259,4 |
| 0,01 | 1 000 | 1,001 | 271,7 |

Hãy nhìn dọc cột cuối. Khi bước co lại, các con số ổn định dần, và nếu lấy thêm chữ số ta thấy chúng dừng ở 271,8. Đáp số này không phụ thuộc vào cuốn sổ của bạn, và @fig:f5-03-step-to-rate cho thấy các bậc thang áp sát nó ra sao.

::: figure fig:f5-03-step-to-rate {fig=f5-03-step-to-rate width=1 alt="Hai đồ thị số cây theo ngày, từ 100 cây ở ngày 0. Hình a: ba đường gồm những đoạn thẳng kết thúc ở ngày 10 tại 200 với một bước, 225 với hai bước và 259 với mười bước. Đường cong trơn ở phía trên chúng kết thúc tại 272. Hình b: đường cong trơn với ba đường thẳng đi từ điểm của nó ở ngày 0. Đường tới ngày 10 có độ dốc 17,2, đường tới ngày 5 có độ dốc 13,0, và đường tiếp xúc với đường cong có độ dốc 10."}
Từ bước tới tốc độ, cho một đám 100 cây tăng 0,1 mỗi ngày trên mỗi cây. (a) Bước càng nhỏ, đường gãy càng sát một đường cong trơn. (b) Khi ngày thứ hai tiến về ngày thứ nhất, độ dốc trung bình dừng ở 10 cây mỗi ngày, độ dốc của đường cong tại điểm ấy.
:::

## Tốc độ tại một thời điểm

Khi bước đã co hết cỡ thì còn lại gì? Số cây mà một bước thêm vào tiến về không, và thời gian của bước cũng vậy. Nhưng số thứ nhất chia cho số thứ hai thì ổn định ở một giá trị xác định, đó là tốc độ tại thời điểm ấy. Đồng hồ trên xe máy chỉ một tốc độ như thế: ngay lúc này là 40 km/h.

*Nhắc lại một chút giải tích.* Tốc độ trung bình giữa hai thời điểm là lượng thay đổi chia cho thời gian, $\Delta N / \Delta t$. Trên đồ thị, nó là độ dốc của đường thẳng đi qua hai điểm của đường cong. Hãy đưa điểm thứ hai tiến về điểm thứ nhất. Nếu độ dốc ổn định ở một giá trị thì giá trị ấy là đạo hàm, viết là $dN/dt$. Đơn vị của nó là đơn vị của $N$ chia cho đơn vị của $t$, ở đây là cây mỗi ngày. Chương này dùng hai điều: đạo hàm của $e^{at}$ là $a\,e^{at}$, và đạo hàm của $\ln x$ là $1/x$ khi $x$ dương.

Với đường cong trơn, tốc độ trung bình trong mười ngày là 17,2 cây mỗi ngày. Trong năm ngày, nó là 13,0; trong một ngày là 10,5; và trong một phần mười ngày là 10,05. Tại thời điểm đầu tiên, nó là 10 cây mỗi ngày, tức 0,1 mỗi ngày cho mỗi cây trong 100 cây.

::: derivation der:f5-03-step-to-rate (Từ quy tắc theo bước tới tốc độ) {lean="none: the step from a rule with steps to an equation is a choice of model, and the limit is the definition of the derivative"}
Gọi số cây là $N$, tốc độ tăng trưởng của mỗi cây là $r$ và độ dài của bước là $\Delta t$. Số cây ở cuối một bước là số cây ở đầu bước cộng với số cây mới:
$$ N(t + \Delta t) = N(t) + r\,N(t)\,\Delta t. $$
Chuyển $N(t)$ sang vế kia rồi chia cho $\Delta t$. Vế trái bây giờ là tốc độ trung bình trong bước:
$$ \frac{N(t + \Delta t) - N(t)}{\Delta t} = r\,N(t). $$
Cho bước tiến về không. Vế trái tiến tới đạo hàm, còn vế phải giữ nguyên:
$$ \frac{dN}{dt} = r\,N. $$ {#eq:f5-03-growth}
:::

Hãy đọc to @eq:f5-03-growth: *tại mỗi thời điểm, đám lục bình có thêm cây với tốc độ $r$ cho mỗi cây đang có.* Đường cong tuân theo nó là $N = N_0 e^{rt}$, với $N_0$ cây lúc đầu. Đạo hàm của nó bằng $r$ nhân với chính $N$. Đây là [[exponential-growth>|tăng trưởng theo tiềm năng sinh học]], nay được viết thành một định luật cho từng thời điểm. Sau mười ngày, nó cho $100 \times e^{1} = 271.8$, đúng chỗ bảng của ta dừng lại.

## Khi nào nên dùng tốc độ

Một loài phù du chỉ bay vài ngày trong một mùa thì nên được tả bằng bước một năm. Với một loài cây đẻ nhánh vào bất cứ giờ nào, hay với men trong khối bột, hãy dùng tốc độ.

Phương trình bỏ qua vài điều. Nó nói tới 271,8 cây, mà chẳng ao nào có 0,8 cây: con số trơn ấy đại diện cho một số đếm lớn. Chương 12, Những con số nhỏ, bàn về đám chỉ có ba cây. Phương trình cũng coi $r$ là cố định. Nếu tuần nào bạn cũng đếm và thấy mức tăng tính cho mỗi cây giảm dần khi ao đầy lên, thì phương trình sai với cái ao ấy. Chương 4, Giới hạn của tăng trưởng, sẽ sửa nó.

::: check chk:f5-03-rate-now
Trưa nay, tốc độ của đám lục bình là 10 cây mỗi ngày. Một người bạn nói: "Vậy trưa mai sẽ có đúng 10 cây mới." Câu ấy sai ở đâu, và con số thật của mô hình lớn hơn hay nhỏ hơn?
:::
