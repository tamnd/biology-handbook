---
title: Hai đỉnh chạm nhau
source: content/F7-laboratory-methods/06-columns/06-two-peaks-that-touch.md
source_hash: "321eb1a9"
translator: agent:f7-ch06
reviewed_by: ""
---

Nhìn từ xa, hai người ngồi trên ghế đá trông như một bóng rộng. Đến gần hơn, giữa họ có một khoảng trống. Không ai nhích đi cả. Vệt nhoè quanh mỗi người đã hẹp hơn khoảng cách giữa hai người.

Trong một sắc ký đồ, hai protein có thể ra sát nhau, và hai quả đồi của chúng nhập vào nhau. "Chúng gần như đã tách" là một ý kiến. Ta muốn một con số.

## Khoảng cách so với độ rộng

Có thể đọc hai độ dài trên đồ thị. Một là khoảng cách giữa hai chóp. Hai là độ rộng của mỗi đỉnh ở đáy: hãy kẻ một đường thẳng dọc theo mỗi sườn, ở nơi dốc nhất, và đánh dấu chỗ hai đường gặp mặt đất. Với đường cong hình chuông, độ rộng này bằng bốn độ lệch chuẩn.

Khoảng cách 1 mL là một thung lũng rộng giữa hai đỉnh 0,2 mL, và chẳng là thung lũng nào giữa hai đỉnh 3 mL. Vậy hãy chia cái này cho cái kia.

::: definition def:f7-06-resolution (Độ phân giải của hai đỉnh) {lean="none: a term of laboratory work"}
**Độ phân giải của hai đỉnh** là khoảng cách giữa hai chóp chia cho trung bình của hai độ rộng ở đáy: $R_\mathrm{s} = 2 (V_2 - V_1)/(w_1 + w_2)$. Nó không có đơn vị. Khi $R_\mathrm{s} = 1$, hai chóp cách nhau đúng một độ rộng ở đáy.
:::

Các nhà hoá học trên thế giới đã thống nhất viết như vậy [@ettre1993]. @fig:f7-06-two-peaks cho thấy hai độ dài, và bên dưới là hình dáng của ba giá trị.

::: figure fig:f7-06-two-peaks {fig=f7-06-two-peaks width=1 alt="Phía trên, hai đường cong hình chuông cao bằng nhau, chồng lên nhau một ít. Một mũi tên giữa hai chóp chỉ khoảng cách, và một thanh dưới mỗi đỉnh chỉ độ rộng ở đáy, giữa hai đường thẳng dọc theo sườn. Phía dưới, hai đỉnh bằng nhau với tổng của chúng vẽ bằng đường đen. Độ phân giải 0,5: một quả đồi rộng, 16 phần trăm. Độ phân giải 1,0: hai quả đồi với một thung lũng, 2,3 phần trăm. Độ phân giải 1,5: một nền phẳng giữa hai quả đồi, 0,13 phần trăm."}
Trên: hai độ dài, ở đây với độ phân giải bằng 1. Dưới: ba giá trị của độ phân giải. Đường đen là điều máy dò thấy. Số phần trăm là phần của mỗi đỉnh nằm nhầm phía khi cắt ở giữa.
:::

Trong hình nhỏ thứ nhất, máy dò vẽ *một* quả đồi, không có dấu hiệu nào của hai. Vì vậy một đỉnh đơn trơn tru không phải là bằng chứng cho một protein duy nhất.

::: example ex:f7-06-resolution (Một con số cho hai đỉnh, với số đặt ra)
Hai protein ra ở 10,0 và 10,6 mL. Mỗi đỉnh rộng 0,8 mL ở đáy.

*Độ phân giải.* $R_\mathrm{s} = 2 \times (10.6 - 10.0)/(0.8 + 0.8) = 0.75$.

*Cắt ở giữa cho điều gì?* Độ lệch chuẩn của mỗi đỉnh là $0.8/4 = 0.2$ mL. Chỗ cắt ở 10,3 mL cách mỗi chóp 0,3 mL, tức 1,5 độ lệch chuẩn. Bảng của đường cong hình chuông cho 6,7 phần trăm nằm ngoài điểm này. Vậy mỗi nửa chứa 93,3 phần trăm protein đúng và 6,7 phần trăm protein sai.

*Có cách nào sạch hơn không?* Hãy chỉ lấy những gì ra sau 10,6 mL. Chóp thứ nhất cách đó 3 độ lệch chuẩn, và 0,13 phần trăm của protein thứ nhất nằm ngoài. Nhưng bạn chỉ giữ được một nửa protein thứ hai.

*Điều cần nhớ.* Chỗ bạn cắt là sự lựa chọn giữa độ sạch và hiệu suất.
:::

::: check chk:f7-06-resolution-value
Hai đỉnh nằm ở 20 và 23 mL, với độ rộng ở đáy 1,8 và 2,2 mL. Hãy tính độ phân giải.
:::

## Một cột dài hơn

Cuộc đua ở @sec:three-colours-leave-one-by-one đã cho một gợi ý. Số bước gấp bốn làm khoảng cách lớn gấp bốn mà độ rộng chỉ lớn gấp hai. Với một cột thật, điều tương tự suy ra từ một giả định.

::: proposition prop:f7-06-root-of-length (Độ phân giải tăng theo căn bậc hai của độ dài) {lean="none: a statement on sums of independent volumes, with its proof in the text"}
Một cột gồm $k$ đoạn bằng nhau, đoạn này nối sau đoạn kia. Thể tích mà một phân tử cần cho một đoạn không phụ thuộc vào thể tích nó đã cần cho các đoạn khác. Khi ấy độ phân giải của hai chất trên cả cột bằng $\sqrt{k}$ lần độ phân giải của chúng trên một đoạn.
:::

::: proof
Với một đoạn, gọi trung bình và phương sai của thể tích mà chất 1 cần là $a_1$ và $s_1^2$, và của chất 2 là $a_2$ và $s_2^2$. Phương sai là bình phương của độ lệch chuẩn.

Thể tích cho cả cột là tổng của $k$ phần. Trung bình luôn cộng được, nên hai đỉnh nằm ở $k a_1$ và $k a_2$, và khoảng cách là $k (a_2 - a_1)$.

Phương sai cộng được khi các phần độc lập với nhau, và đó là điều ta đã giả định. Vậy phương sai của chất 1 là $k s_1^2$, và độ lệch chuẩn của nó là $\sqrt{k}\, s_1$. Độ rộng ở đáy gấp bốn lần số ấy, $4 \sqrt{k}\, s_1$. Với chất 2 cũng vậy.

Đặt những điều này vào định nghĩa:

$$R_\mathrm{s} = \frac{2 k (a_2 - a_1)}{4\sqrt{k}\, s_1 + 4\sqrt{k}\, s_2} = \sqrt{k} \cdot \frac{2 (a_2 - a_1)}{4 s_1 + 4 s_2}$$

Phân số bên phải là độ phân giải của một đoạn, và đó là điều phải chứng minh.
:::

Bây giờ hãy trở lại độ phân giải 0,75. Ta muốn 1,5, tức gấp đôi. Vậy cột phải dài gấp $2^2 = 4$ lần. Khi ấy hai đỉnh nằm ở 40,0 và 42,4 mL, và mỗi đỉnh rộng 1,6 mL. Hãy kiểm lại: $2 \times 2.4/3.2 = 1.5$. Phần nằm nhầm phía giảm từ 6,7 xuống 0,13 phần trăm.

Còn cái giá? Lần chạy mất thời gian gấp bốn và cần dung dịch đệm gấp bốn. Mỗi đỉnh rộng gấp đôi theo thể tích, nên protein ra loãng gấp đôi. Độ phân giải gấp mười sẽ đòi một cột dài gấp một trăm.

Còn hai cách khác. *Hạt nhỏ hơn* đặt nhiều chặng dừng hơn vào cùng độ dài, nhưng khi ấy chất lỏng khó chảy qua hơn. *Một lí do dừng khác* dời chính các chóp. Hai protein cùng kích thước có thể khác nhau về điện tích, và khi ấy một cột tích điện tách được thứ mà không cột kích thước nào tách nổi.

::: pitfall pit:f7-06-rule-has-limits (Khi quy tắc căn bậc hai không đúng)
Chứng minh trên dùng một chất lỏng giữ nguyên từ đầu đến cuối. Khi muối tăng dần, protein ngồi yên trong phần lớn lần chạy, nên độ dài thêm vào giúp ít hơn. Một giọt mẫu quá lớn, hay một lớp hạt bị nứt, cũng làm đỉnh rộng ra, và không độ dài nào sửa được điều ấy.
:::

::: check chk:f7-06-how-long
Trên một cột 20 cm, hai đỉnh có độ phân giải 0,6. Một cột cùng loại dài bao nhiêu thì cho 1,2, và một lần chạy 30 phút sẽ thành bao lâu?
:::

## Mực trên giấy, hai lần

Một dải giấy là một cái cột dẹt. Tập F3 đã tách các màu của một chiếc lá theo cách này, trong @lab:f3-16-leaf-pigments. Nhà hoá học mô tả một màu bằng một tỉ số: màu đã đi bao xa, chia cho quãng đường mà mép nước đã đi. Tỉ số ấy là tính chất của màu, hay của buổi chiều mà bạn đo nó?

::: lab lab:f7-06-ink-twice (Một màu có giữ tỉ số của nó không?) {kind=home kit=kitchen adult=false hazard=0 minutes=90 days=1 replicates=5 people=none organisms="" control="one strip with a pencil line and no ink, to see whether the paper or the water brings a colour"}
*Câu hỏi.* Tỉ số của một màu có như nhau trên một dải khác, trong một lần chạy dài hơn, và với một chấm đậm hơn không?

*Dự đoán của bạn.* Bạn chờ có thay đổi ở trường hợp nào trong ba trường hợp? Hãy viết ra, kèm một lí do lấy từ cuộc đua có nhiều chặng dừng nhỏ.

::: safety
Hãy dùng bút dạ rửa được bằng nước, trên một cái khay cũ, vì mực làm bẩn vải. Chất lỏng là nước máy, và không nếm thứ gì. Khi cắt, hãy hướng kéo ra xa các ngón tay.
:::

*Bạn cần* giấy lọc cà phê màu trắng, kéo, bút chì, thước kẻ, ba cái cốc, nước máy, và một cây bút dạ rửa được. Hãy thử trước vài cây bút màu sẫm và giữ lại một cây cho hai màu rõ ràng.

*Các bước.*

1. Cắt 16 dải cùng độ rộng, chừng bằng ngón tay cái. Kẻ một đường bút chì cách một đầu của mỗi dải 2 cm. Đánh số các dải ở đầu kia.
2. Lập ba nhóm, mỗi nhóm năm dải. Nhóm *ngắn* nhận một chấm mực nhỏ trên đường kẻ và sẽ chạy cho đến khi nước cao hơn đường kẻ 4 cm. Nhóm *dài* nhận cùng một chấm như thế và sẽ chạy đến 8 cm. Nhóm *đậm* nhận mười chấm ở cùng một chỗ, để khô sau mỗi chấm, và sẽ chạy đến 8 cm.
3. Dải cuối không có mực. Nó là đối chứng.
4. Rút thăm thứ tự chạy của các dải, để không nhóm nào chiếm hết những lần chạy lúc ấm hay lúc muộn.
5. Dựng mỗi dải trong một ít nước. Đường bút chì phải ở trên mặt nước. Lấy dải ra khi nước chạm mốc, và kẻ ngay một đường bút chì ở mép nước.
6. Khi dải đã khô, đo từ đường xuất phát đến *giữa* màu đi xa nhất, và từ đường xuất phát đến mép nước.

*Từ bảng tới câu trả lời.* Tính tỉ số cho từng dải, rồi tính trung bình và độ lệch chuẩn cho từng nhóm. Trước hết hãy so nhóm ngắn với nhóm dài. Chênh lệch của hai trung bình có lớn hơn độ tản bên trong các nhóm không? Rồi so nhóm dài với nhóm đậm. Hãy đo cả chiều cao của các vết. Sau quãng đường gấp đôi, một vết cao gần gấp hai hay gần gấp $\sqrt{2} = 1.4$ lần?

*Điều gì có thể sai.* Mép nước có thể chạy tiếp sau khi bạn lấy dải ra. Nước cũng bay hơi khỏi giấy trong lúc nó leo lên.

*Dọn dẹp.* Các dải bỏ vào thùng giấy, và nước đổ xuống bồn.

*Tiếp theo.* Tỉ số có đổi với một loại giấy khác, như khăn giấy nhà bếp, không?
:::

Một tỉ số thuộc về một màu *và* một thứ giấy *và* một chất lỏng. Vì thế một mẫu đã biết phải chạy bên cạnh mẫu chưa biết, trên giấy cũng như trên mọi cái cột.
