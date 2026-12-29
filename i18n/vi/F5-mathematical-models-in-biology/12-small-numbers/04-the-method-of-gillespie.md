---
title: Phương pháp của Gillespie
source: content/F5-mathematical-models-in-biology/12-small-numbers/04-the-method-of-gillespie.md
source_hash: "6cbc9264"
translator: agent:f5-ch12
reviewed_by: ""
---

Vào thập niên 1970, Daniel Gillespie hỏi làm sao theo dõi từng phân tử trong một giọt nhỏ, khi các phương trình chỉ biết những lượng trơn tru. Câu trả lời đầy đủ ra mắt năm 1977, và nó cần hai số ngẫu nhiên cho mỗi bước [@gillespie1977].

Bạn có thể lấy bảng của @sec:chance-steps-of-a-count và gieo xúc xắc cho mỗi khoảng ngắn $dt$: lên, xuống hoặc không có gì. Với $dt = 0.1$ phút, trong 100 lần gieo có 92 lần không có gì xảy ra. Cách này chậm, và cũng hơi sai, vì hai bước có thể rơi vào cùng một khoảng $dt$. Gillespie hỏi hai câu khác. *Khi nào* có bước tiếp theo? Và đó là bước *nào*?

## Khi nào có bước tiếp theo?

Hãy cộng tốc độ của mọi bước có thể xảy ra lúc này. Với số đếm của ta, đó là $k$ để lên và $g\,n$ để xuống, nên

$$ a = k + g\,n $$ {#eq:f5-12-total-rate}

là tốc độ để một điều bất kì xảy ra.

Xác suất để không có gì xảy ra trong một khoảng dài $w$ là bao nhiêu? Hãy cắt khoảng này thành nhiều mẩu ngắn. Không được có gì xảy ra trong mẩu nào, nên ta nhân các xác suất. Xác suất để vẫn còn đang chờ giảm theo cùng một tỉ lệ ở mỗi mẩu. Đó là [[exponential-decay|sự suy giảm theo hàm mũ]], và xác suất phải chờ lâu hơn $w$ là $e^{-a w}$.

Bây giờ hãy lật ngược lại. Lấy một số ngẫu nhiên $u$ giữa 0 và 1, mọi giá trị dễ xảy ra như nhau, và hỏi thời gian chờ nào có xác suất này:

$$ u = e^{-a w}, \qquad w = \frac{-\ln u}{a} . $$ {#eq:f5-12-wait}

::: derivation der:f5-12-wait (Công thức cho đúng các thời gian chờ) {lean="none: a short argument about one random number, written out here"}
Thời gian $w$ tính ra dài hơn một thời gian $t$ khi $-\ln u > a\,t$. Điều này cũng là $u < e^{-a t}$. Vì mọi giá trị của $u$ giữa 0 và 1 dễ xảy ra như nhau, xác suất để $u$ nằm dưới $e^{-a t}$ chính là $e^{-a t}$. Đó là xác suất không có bước nào trong thời gian $t$, đúng như phải có.
:::

Hãy thử xem. Một $u$ gần 1 cho thời gian chờ gần 0, và một $u$ gần 0 cho thời gian chờ dài. Thời gian chờ trung bình là $1/a$, nên khi có nhiều phân tử thì các lần chờ đều ngắn.

## Đó là bước nào?

Mỗi bước nhận phần mà tốc độ của nó chiếm trong tổng. Bước lên có phần $k/a$, và bước xuống có phần $g\,n/a$. Lấy số ngẫu nhiên thứ hai $u$. Nếu nó nhỏ hơn $k/a$ thì đi lên. Nếu không thì đi xuống. @fig:f5-12-gillespie-strip vẽ hai câu hỏi thành một cái đồng hồ và một cái thước.

::: figure fig:f5-12-gillespie-strip {fig=f5-12-gillespie-strip width=1 alt="Bốn ô. 1, cộng tốc độ: năm sợi lượn sóng, 0,4 lên, 0,5 xuống, tổng là 0,9. 2, khi nào: một cái đồng hồ, chờ 0,32 phút. 3, bước nào: một cái thước từ 0 đến 1, chia tại 0,44 thành lên và xuống, với một dấu tại 0,62 trong phần ghi xuống. 4, thực hiện: bốn sợi lượn sóng và một sợi bị vỡ thành từng mẩu."}
Một vòng của phương pháp, hàng thứ hai của bảng dưới đây. (1) Năm RNA thông tin cho tổng tốc độ 0,9 trong một phút. (2) Số ngẫu nhiên thứ nhất quyết định thời gian chờ. (3) Số thứ hai chọn bước. (4) Còn lại bốn RNA thông tin.
:::

::: algorithm alg:f5-12-gillespie (Thuật toán Gillespie cho một số đếm)
Bắt đầu với thời gian $t = 0$ và một số đếm $n$.

1. Tính tốc độ của mỗi bước có thể xảy ra rồi cộng lại: $a = k + g\,n$. Nếu $a = 0$ thì dừng, vì không còn gì có thể xảy ra nữa.
2. Lấy một số ngẫu nhiên $u$ và đặt thời gian chờ $w = -\ln u / a$. Đưa thời gian tiến thêm $w$.
3. Lấy một số ngẫu nhiên mới $u$. Nếu $u < k/a$ thì đổi $n$ thành $n + 1$. Nếu không thì đổi $n$ thành $n - 1$.
4. Ghi lại thời gian và số đếm, rồi trở lại bước 1.
:::

Đây là **thuật toán Gillespie**. Gillespie viết rằng nó "never approximates infinitesimal time increments", tức là không bao giờ thay những khoảng thời gian vô cùng nhỏ bằng các bước hữu hạn [@gillespie1977]. Mỗi lần chạy là một lịch sử có thể có, được rút ra với các xác suất của mô hình. Khi có nhiều loại bước hơn, cái thước có thêm nhiều phần.

## Bốn vòng tính tay

Lấy gene của phần trước, với $k = 0.4$ và $g = 0.1$ trong một phút, và bắt đầu với 4 RNA thông tin. Các số ngẫu nhiên trong bảng này được đặt ra. Hãy tính hàng đầu bằng máy tính bỏ túi.

| Số RNA thông tin | Tổng tốc độ | Số thứ nhất | Chờ (phút) | Thời gian (phút) | Phần lên | Số thứ hai | Bước |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 0,8 | 0,37 | 1,24 | 1,24 | 0,50 | 0,21 | lên 5 |
| 5 | 0,9 | 0,75 | 0,32 | 1,56 | 0,44 | 0,62 | xuống 4 |
| 4 | 0,8 | 0,12 | 2,65 | 4,21 | 0,50 | 0,85 | xuống 3 |
| 3 | 0,7 | 0,56 | 0,83 | 5,04 | 0,57 | 0,43 | lên 4 |

::: example ex:f5-12-third-round (Vòng thứ ba, viết đầy đủ)
Tổng tốc độ là $0.4 + 0.1 \times 4 = 0.8$ trong một phút, và thời gian chờ là $-\ln 0.12/0.8 = 2.65$ phút. Đồng hồ đi từ 1,56 đến 4,21 phút. Phần của bước lên là $0.4/0.8 = 0.5$. Số thứ hai, 0,85, không nhỏ hơn 0,5, nên một RNA thông tin mất đi và còn lại 3.
:::

Các con số của riêng bạn sẽ cho một lịch sử khác, và không lịch sử nào là lịch sử đúng duy nhất. Nhưng nếu máy tính chạy 10 000 tế bào trong một giờ, tỉ lệ của các số đếm phải gần với ngọn đồi của @fig:f5-12-hill-at-rest cho $m = 4$. Đây là một phép thử tốt cho chương trình, vì ở đây ta biết đáp án.

::: check chk:f5-12-zero-rate
Một số đếm có $k = 0$ và bắt đầu tại $n = 3$. Hãy theo dõi phương pháp bằng lời. Lần chạy kết thúc thế nào, và bước 1 nhận ra điều đó ở đâu?
:::

::: simulation sim:f5-12-birthdeath (Mười nghìn tế bào cùng một quy tắc) {sim=birthdeath}
Chương trình `birthdeath` tạo ra và làm mất từng phân tử một trong 10 000 tế bào giống nhau. Mỗi tế bào tạo phân tử với tốc độ $k = 1$ mỗi phút, và mỗi phân tử mất đi với tốc độ $g = 0.1$ mỗi phút. Hai số này là tự đặt ra. Sự ngẫu nhiên định lúc nào có sự kiện, và một số mầm cho một kết quả. Chương trình ghi các tế bào vào `sims/F5/birthdeath/out/`, với 20 sự kiện đầu của một tế bào trong `events.csv`. Sau 100 phút, trung bình là 9,97 phân tử, còn $k/g$ là 10. Phương sai là 9,77, cũng gần 10. Các tế bào có cùng tốc độ và điểm xuất phát, nhưng có tế bào mang 0 phân tử, có tế bào mang 24. Độ lệch chuẩn bằng 31 phần trăm trung bình.

*Điều nó bỏ qua.* Nhiều gene thật hoạt động từng đợt, và khi ấy phương sai lớn hơn trung bình. Tế bào thật còn lớn lên, phân chia và chia nhau phân tử. Ở đây phân tử không làm đổi tốc độ tạo phân tử mới.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F5/birthdeath -k 100 -cells 1000`. Trung bình là 999 phân tử, và độ lệch chuẩn bằng 3 phần trăm trung bình. Sau đó hãy chạy với `-k 10 -g 1 -minutes 10`, để hai tốc độ lớn gấp mười. Trước hết hãy nói trung bình và phương sai ra sao.
:::

## Khi nào nên bỏ công tính đến may rủi?

Phương pháp này chính xác và chậm, vì nó thực hiện từng bước một. Với một triệu bản sao của một protein, độ tản tương đối là $1/\sqrt{10^6} = 0.001$, và phương trình trơn là đủ tốt. Vậy trước hết hãy đếm. Với hàng nghìn trở lên, hãy dùng phương trình. Với vài chục, hãy dùng xác suất. Và hãy dùng xác suất mỗi khi số không có ý nghĩa, vì một lượng trơn có thể tụt xuống 0,3 con vật rồi lại tăng lên. Một con vật thật thì không thể.
