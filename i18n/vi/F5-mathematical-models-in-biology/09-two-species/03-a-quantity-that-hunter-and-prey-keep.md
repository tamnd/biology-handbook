---
title: Một đại lượng mà kẻ săn và con mồi giữ lại
source: content/F5-mathematical-models-in-biology/09-two-species/03-a-quantity-that-hunter-and-prey-keep.md
source_hash: "acd48b69"
translator: agent:f5-ch09
reviewed_by: ""
---

Một đứa trẻ trên xích đu đi nhanh ở dưới thấp và chậm ở trên cao. Tốc độ và độ cao đều thay đổi mọi lúc. Nhưng một tổng nào đó của hai thứ thì giữ nguyên, miễn là không ai đẩy và không có gì cọ xát. Vật lí gọi tổng ấy là năng lượng. Nếu biết nó, bạn biết xích đu lên được cao đến đâu mà không cần theo dõi từng giây.

Thỏ và linh miêu cũng dao động. Hai phương trình có giữ lại điều gì không? Có, và một cái máy tính bỏ túi có thể cho thấy điều đó. Hãy lấy lượt chạy từ 100 thỏ và 20 linh miêu, và ở mỗi thời điểm tính

$$ V = 0.01 x - 0.5 \ln x + 0.04 y - 0.8 \ln y. $$

| Năm | Thỏ $x$ | Linh miêu $y$ | $V$ |
| --- | --- | --- | --- |
| 0 | 100,0 | 20,0 | $-2.90$ |
| 2 | 46,3 | 35,0 | $-2.90$ |
| 4 | 21,0 | 23,2 | $-2.90$ |
| 6 | 25,4 | 13,2 | $-2.90$ |
| 8 | 52,1 | 10,0 | $-2.90$ |
| 10 | 97,7 | 16,8 | $-2.90$ |

Thỏ giảm còn một phần năm rồi lại tăng, linh miêu tăng hơn ba lần rồi lại giảm, còn cột cuối thì không nhúc nhích. (Các trạng thái lấy từ lượt chạy các phương trình của chính chúng tôi với bước nhỏ.)

::: definition def:f5-09-conserved-quantity (Đại lượng bảo toàn) {lean="none: a name for a kind of function; the proposition after it has the statement"}
**Đại lượng bảo toàn** của một mô hình là một số tính từ trạng thái mà giữ nguyên giá trị dọc theo mỗi lượt chạy. Các lượt chạy khác nhau có thể có giá trị khác nhau.
:::

## Công thức từ đâu ra

Trước hết là một điều nhắc lại. Đạo hàm của $\ln x$ là $1/x$. Nếu $x$ thay đổi theo thời gian, quy tắc dây chuyền cho

$$ \frac{d}{dt} \ln x = \frac{1}{x} \frac{dx}{dt}. $$ {#eq:f5-09-log}

Nói bằng lời: tốc độ thay đổi của logarit là mức tăng trên mỗi cá thể. Đó là lí do logarit có mặt ở đây.

::: derivation der:f5-09-guess-v (Cách tìm ra đại lượng này)
Hãy chia mỗi phương trình cho con số của chính nó. Mức tăng trên mỗi con mồi là $a - by$, và mức tăng trên mỗi kẻ săn mồi là $dx - c$. Cái thứ nhất chỉ chứa $y$, và cái thứ hai chỉ chứa $x$.

Vậy mức tăng trên mỗi con mồi nhân với mức tăng trên mỗi kẻ săn mồi có thể viết theo hai cách:

$$ (dx - c) \cdot \frac{1}{x} \frac{dx}{dt} \; = \; (dx - c)(a - by) \; = \; (a - by) \cdot \frac{1}{y} \frac{dy}{dt}. $$

Đưa hai đầu về một vế:

$$ \left( d - \frac{c}{x} \right) \frac{dx}{dt} + \left( b - \frac{a}{y} \right) \frac{dy}{dt} = 0. $$

Dấu ngoặc thứ nhất là đạo hàm của $dx - c \ln x$, và dấu ngoặc thứ hai là đạo hàm của $by - a \ln y$. Vậy vế trái là tốc độ thay đổi của tổng cả hai. Một thứ có tốc độ thay đổi bằng không thì giữ nguyên.
:::

::: proposition prop:f5-09-conserved (Kẻ săn và con mồi giữ một đại lượng)
Cho $a$, $b$, $c$ và $d$ lớn hơn không. Dọc theo mỗi nghiệm của @eq:f5-09-prey và @eq:f5-09-hunter với $x$ và $y$ lớn hơn không, đại lượng
$$ V = d x - c \ln x + b y - a \ln y $$ {#eq:f5-09-v}
không thay đổi.

::: proof
Cả hai con số lớn hơn không, nên các logarit tồn tại. Theo quy tắc dây chuyền và @eq:f5-09-log,
$$ \frac{dV}{dt} = \left( d - \frac{c}{x} \right) \frac{dx}{dt} + \left( b - \frac{a}{y} \right) \frac{dy}{dt}. $$
Thay $dx/dt = x(a - by)$ và $dy/dt = y(dx - c)$ vào. Trong tích thứ nhất $x$ triệt tiêu, và trong tích thứ hai $y$ triệt tiêu:
$$ \frac{dV}{dt} = (dx - c)(a - by) + (by - a)(dx - c) = 0, $$
vì $by - a$ là $-(a - by)$. Một đại lượng có tốc độ bằng không ở mọi thời điểm thì không đổi.
:::
:::

Các đơn vị cũng khớp. Trong $dx$ và $c$, đơn vị là một trên năm, và trong $by$ và $a$ cũng vậy. Mỗi số hạng trong bốn số hạng của $V$ là một tốc độ.

## Vì sao các vòng khép kín

Hãy nhìn phần của con mồi, $dx - c \ln x$. Khi $x$ nhỏ, logarit làm nó lớn. Khi $x$ lớn, số hạng đầu làm nó lớn. Ở giữa, nó có một chỗ thấp nhất, nơi độ dốc $d - c/x$ bằng không: tại $x = c/d$. Phần của kẻ săn mồi có chỗ thấp nhất tại $y = a/b$. Vậy $V$ trên mặt phẳng pha là một cái bát, có một điểm thấp nhất nằm ở chỗ đứng yên, nơi ví dụ của ta có $V = -3.05$.

Một lượt chạy giữ nguyên độ cao của nó trong bát. Mọi điểm có cùng độ cao làm thành một vòng quanh đáy, và lượt chạy đi quanh trên vòng đó. Trên vòng không có chỗ nào mà cả hai tốc độ đều bằng không, nên lượt chạy không thể dừng. Nó trở lại chỗ bắt đầu rồi làm lại y như trước. @fig:f5-09-rings cho thấy vài vòng như vậy. (Math 3.0, Tập N4, có chứng minh rằng mỗi vòng đều khép kín.)

::: figure fig:f5-09-rings {fig=f5-09-rings width=1 alt="Phần a: bốn vòng kín quanh điểm đứng yên ở 50 thỏ và 20 linh miêu, vòng ngoài cùng đi từ khoảng 9 đến 150 thỏ, với các mũi tên quay ngược chiều kim đồng hồ. Phần b: vòng đi qua 100 thỏ là đường đứt nét, và các điểm của bảng tính tay rời khỏi vòng rồi xoắn ra ngoài."}
(a) Các vòng có $V$ bằng nhau. Mỗi điểm bắt đầu có vòng riêng của nó mãi mãi. (b) Các điểm của cách tính tay với bước nửa năm rời khỏi vòng. Các phương trình không làm điều đó; bước dài làm điều đó.
:::

Điều này có hai công dụng.

**Nó cho biết mô hình nói gì về một cú đẩy.** Giả sử một mùa đông khắc nghiệt giết một nửa số thỏ. Trạng thái bây giờ nằm trên một vòng khác, và nó ở lại đó. Không có gì đưa nó về vòng cũ. Một chu trình như vậy gọi là trung tính. Hãy so với [[limit-cycle|chu trình giới hạn]] của Chương 8, Nhịp điệu, một vòng kéo những lượt chạy ở gần nó trở về với nó.

**Nó kiểm tra một chương trình.** Hãy tính $V$ cho bảng tính tay của mục trước. Nó bắt đầu ở $-2.90$, sau hai năm là $-2.78$, và sau mười hai năm là $-1.97$. Phần (b) của @fig:f5-09-rings cho thấy các điểm tính tay xoắn ra ngoài. Ai tin chúng sẽ báo rằng thỏ và linh miêu dao động ngày càng dữ. Đó là lỗi của bước dài.

## Một vòng dài bao lâu?

::: derivation der:f5-09-period (Chu kì của một vòng nhỏ)
Gọi $u = x - x^*$ và $w = y - y^*$ là các khoảng cách nhỏ tới chỗ đứng yên. Từ $dx/dt = -b x (y - y^*)$ và $dy/dt = d y (x - x^*)$, với $x$ gần $x^* = c/d$ và $y$ gần $y^* = a/b$:

$$ \frac{du}{dt} \approx -\frac{bc}{d} w, \qquad \frac{dw}{dt} \approx \frac{ad}{b} u. $$

Lấy tốc độ thay đổi thêm một lần nữa, rồi thay phương trình thứ hai vào phương trình thứ nhất: $\frac{d^2 u}{dt^2} \approx -a c u$. Đây là phương trình của một dao động. Nghiệm của nó là sin và côsin của $\sqrt{ac}\, t$, và chúng lặp lại sau

$$ T = \frac{2 \pi}{\sqrt{a c}}. $$ {#eq:f5-09-period}
:::

::: example ex:f5-09-period (Mười năm, vì ta đã chọn như thế)
Với $a$ bằng 0,8 và $c$ bằng 0,5 mỗi năm, một vòng mất $2\pi/\sqrt{0.4} = 9.9$ năm. Chúng tôi chọn hai con số để kết quả gần mười. Vậy con số mười này không phải là thành công của mô hình. Các vòng lớn hơn mất nhiều thời gian hơn: 10,4 năm từ 100 thỏ và 11,2 năm từ 150 thỏ.
:::

Một phép thử thật sẽ đo $a$ và $c$ bằng một cách khác, rồi nhìn đồng hồ. @sec:a-hunter-that-gets-full có một trường hợp như vậy.

::: check chk:f5-09-same-ring
Có người nói rằng một lượt chạy của ví dụ đi qua 100 thỏ và 20 linh miêu, rồi về sau đi qua 50 thỏ và 15 linh miêu. Hãy dùng $V$ để nói xem điều đó có thể xảy ra không.
:::

::: check chk:f5-09-which-period
Trong một bình, con mồi tăng với tốc độ 0,9 mỗi ngày và kẻ săn mồi chết với tốc độ 0,4 mỗi ngày. @eq:f5-09-period cho chu kì nào?
:::
