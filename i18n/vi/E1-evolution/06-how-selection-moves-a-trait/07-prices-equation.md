---
title: Phương trình Price
source: content/E1-evolution/06-how-selection-moves-a-trait/07-prices-equation.md
source_hash: 42d82d57
translator: agent:e1-ch06
reviewed_by: ""
---

Đến giờ chương này có hai quy luật, một cho tỉ lệ của một allele và một cho trung bình của một tính trạng. Có một quy luật chung nào đứng sau chúng không?

George Price đã tìm ra nó, và nó chiếm hai trang của tạp chí *Nature* năm 1970 [@price1970]. Nó không cần gene, không cần giao phối ngẫu nhiên, cũng không cần đường thẳng. Nó cần bố mẹ, con và một tính trạng đo được. Hãy đi chậm, với một cây bút chì và bảng dưới đây.

## Một bảng cho bốn bố mẹ

Bốn bố mẹ, một ví dụ với các con số bịa ra. Tính trạng là số đốm trên một con bọ. Với mỗi bố mẹ, hãy ghi bốn thứ: giá trị $z$ của nó, số con $w$ của nó, giá trị trung bình của các con đó, và thay đổi $d$ từ bố mẹ sang con.

| Bố mẹ | Số đốm $z$ | Số con $w$ | Số đốm trung bình của con | Thay đổi $d$ |
| --- | --- | --- | --- | --- |
| 1 | 2 | 0 | không có con | 0 |
| 2 | 4 | 2 | 4 | 0 |
| 3 | 6 | 2 | 5 | -1 |
| 4 | 8 | 4 | 7 | -1 |
| Trung bình | 5 | 2 | | |

Trung bình của bố mẹ là $\bar{z} = 5$. Số con trung bình là $\bar{w} = 2$. (Bố mẹ 1 không có con, nên thay đổi của nó không đóng vai trò gì, và ta viết 0.)

Bây giờ hãy tìm trung bình của tám con. Hai con là của bố mẹ 2, với trung bình 4. Hai con là của bố mẹ 3, với trung bình 5. Bốn con là của bố mẹ 4, với trung bình 7. Tất cả có $8 + 10 + 28 = 46$ đốm, và trung bình là $46 / 8 = 5.75$. Trung bình tăng từ 5 lên 5,75, nên thay đổi là $\Delta \bar{z} = 0.75$.

@fig:e1-06-price cho thấy chính những gia đình đó. Hai việc xảy ra cùng lúc, và chúng kéo về hai hướng khác nhau. Bố mẹ nhiều đốm để lại nhiều con hơn, điều này đẩy trung bình lên. Nhưng con của những bố mẹ nhiều đốm có ít đốm hơn bố mẹ, điều này đẩy trung bình xuống. Phương trình Price đo từng lực đẩy.

::: figure fig:e1-06-price {fig=e1-06-price width=1 alt="Hai khung. Khung a: một thang số đốm từ 2 đến 8, hàng trên có bốn bố mẹ ở 2, 4, 6 và 8, và các đường nối mỗi bố mẹ với trung bình của các con ở hàng dưới: bố mẹ đầu không có con, 2 con ở 4, 2 con ở 5, 4 con ở 7. Khung b: ba mũi tên trên một thang của trung bình: từ 5 lên 6,5, ghi chọn lọc cộng 1,5; từ 6,5 xuống 5,75, ghi truyền lại trừ 0,75; và tổng cộng từ 5 đến 5,75, ghi cộng 0,75."}
Bốn bố mẹ và tám con của chúng, một ví dụ với các con số bịa ra. (a) Mỗi đường nối một bố mẹ với trung bình của các con, và số chấm là số con. (b) Thay đổi của trung bình, tách thành hai phần của phương trình Price.
:::

## Lực đẩy của chọn lọc

Trước hết hãy giả vờ rằng mỗi con là một bản sao hoàn hảo của bố mẹ. Khi đó tám con có các giá trị 4, 4, 6, 6, 8, 8, 8, 8, với trung bình 6,5. Riêng chọn lọc sẽ làm trung bình dịch đi 1,5.

Phương trình lấy con số này từ một đại lượng gọi là *hiệp phương sai* của $w$ và $z$, viết là $\operatorname{cov}(w, z)$. Hiệp phương sai nói xem hai thứ có đi cùng nhau không. Với mỗi bố mẹ, hãy lấy khoảng mà $w$ cao hơn trung bình của nó và khoảng mà $z$ cao hơn trung bình của nó, rồi nhân hai số đó với nhau. Sau đó lấy trung bình của các tích.

| Bố mẹ | $w - \bar{w}$ | $z - \bar{z}$ | Tích |
| --- | --- | --- | --- |
| 1 | -2 | -3 | 6 |
| 2 | 0 | -1 | 0 |
| 3 | 0 | 1 | 0 |
| 4 | 2 | 3 | 6 |

Các tích cộng lại bằng 12, và trung bình của chúng là $12/4 = 3$. Vậy $\operatorname{cov}(w, z) = 3$. Nó dương, vì bố mẹ nhiều đốm hơn có nhiều con hơn. Nếu chúng có ít con hơn, nó sẽ âm. Nếu số đốm và số con không liên quan gì đến nhau, nó sẽ gần 0. Hãy chia nó cho giá trị thích nghi trung bình: $3 / 2 = 1.5$, đó là lực đẩy của chọn lọc.

## Lực đẩy của việc truyền lại

Bây giờ hãy thôi giả vờ. Con khác bố mẹ một lượng $d$, và một bố mẹ có nhiều con được tính nhiều lần. Vậy hãy nhân $w$ với $d$ cho mỗi bố mẹ rồi lấy trung bình: $0$, $0$, $-2$ và $-4$ cộng lại bằng $-6$, và trung bình là $-1.5$. Lại chia cho giá trị thích nghi trung bình: $-1.5/2 = -0.75$.

Hai lực đẩy cộng lại bằng $1.5 - 0.75 = 0.75$, đúng thay đổi mà bạn đã tìm ra bằng cách đếm.

::: proposition prop:e1-06-price (Phương trình Price)
Lấy một quần thể bố mẹ hữu hạn. Bố mẹ số $i$ có giá trị $z_i$ của một tính trạng và để lại $w_i$ con, và giá trị trung bình của các con đó là $z_i + d_i$. Mỗi con có một bố mẹ trong danh sách, và số con trung bình $\bar{w}$ lớn hơn 0. Khi đó trung bình của tính trạng thay đổi từ bố mẹ sang con một lượng
$$ \Delta \bar{z} = \frac{\operatorname{cov}(w, z)}{\bar{w}} + \frac{\overline{w d}}{\bar{w}}. $$
:::

Chữ $i$ nhỏ là số thứ tự của bố mẹ trong danh sách. Gạch dài trong $\overline{w d}$ nghĩa là: nhân $w$ với $d$ cho mỗi bố mẹ, rồi lấy trung bình. Phần thứ nhất là thay đổi do chọn lọc. Phần thứ hai là thay đổi giữa bố mẹ và chính con của chúng.

::: proof
Các con của bố mẹ $i$ cộng lại bằng $w_i (z_i + d_i)$. Trung bình trên mọi con là tổng của các số này trên mọi bố mẹ, chia cho tổng số con. Hãy chia cả trên lẫn dưới cho số bố mẹ, và các tổng trở thành trung bình. Vậy trung bình của các con là $\overline{w z}/\bar{w} + \overline{w d}/\bar{w}$.

Hiệp phương sai có thể viết theo cách thứ hai: nhân tung tích $(w - \bar{w})(z - \bar{z})$ rồi lấy trung bình, bạn được $\operatorname{cov}(w, z) = \overline{w z} - \bar{w}\,\bar{z}$. Vậy $\overline{w z}/\bar{w} = \operatorname{cov}(w, z)/\bar{w} + \bar{z}$. Hãy thay điều này vào và trừ đi $\bar{z}$. Phần còn lại chính là mệnh đề.
:::

::: lean prop:e1-06-price
:::

## Nó dùng để làm gì

Phương trình này không phải là một định luật về tự nhiên mà một phép thử có thể bác bỏ. Nó là việc ghi sổ: nó đúng cho mọi bảng bố mẹ và con. Cái lợi của nó là đặt hai câu hỏi rõ ràng cho mọi trường hợp. Tính trạng có đi cùng số con không? Và con khác bố mẹ ra sao?

Các quy luật khác của chương là những trường hợp riêng. Hãy cho $z$ bằng 1 với mỗi bản sao của allele $A$ và bằng 0 với mỗi bản sao của $a$. Khi đó $\bar{z}$ là tỉ lệ $p$, một bản sao của $A$ chỉ cho ra các bản sao của $A$, nên $d = 0$, và phần thứ nhất là công thức của @prop:e1-06-allele-change. Với phương trình nhà chọn giống, phần thứ nhất là $S$. Con chỉ giữ lại một phần khoảng vượt trội của bố mẹ, và phần thứ hai lấy đi chỗ còn lại, nên còn $h^2 S$.

Ở loài sinh sản hữu tính, mỗi con có cả bố lẫn mẹ, và khi đó bạn tính mỗi con một nửa cho mẹ và một nửa cho bố. Tập E8 đi xa hơn dưới tên [[price-equation>|phương trình Price]], và dùng nó để hỏi khi nào thì giúp một họ hàng là có lợi, tính theo số bản sao allele.

::: check chk:e1-06-price-no-link
Trong một quần thể, số con không liên quan gì đến tính trạng, và con trung bình có nhiều hơn bố mẹ một đốm. Hai phần của phương trình Price là bao nhiêu, và trung bình thay đổi thế nào?
:::

::: check chk:e1-06-price-breeder
Trong ví dụ về đậu ở @sec:the-breeders-equation, $S$ là 2,5 và $R$ là 1,0, tính bằng xentimét. Mỗi phần trong hai phần của phương trình Price lớn bao nhiêu?
:::
