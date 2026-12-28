---
title: Một khoảng trung thực
source: content/L5-field-biology/13-counting-what-hides/03-an-honest-range.md
source_hash: "1ab5bc22"
translator: agent:l5-ch13
reviewed_by: ""
---

An và Mai chung một cái lọ. Nó có 200 hạt cườm, 50 hạt màu đỏ, nhưng không ai cho họ biết. An lấy 50 hạt, thấy 9 hạt đỏ và viết "khoảng 259". Mai bỏ chúng lại, lắc, lấy 50 hạt và thấy 16 hạt đỏ. Mai viết "khoảng 152".

Không ai làm sai. Cái khác nhau là may rủi, và có thể tính ra độ lớn của nó.

## Mọi nắm tay cùng một lúc

Bước 1 của chứng minh đếm mọi nắm tay của cái lọ này, và máy tính làm các phép cộng. @fig:l5-13-handfuls cho thấy kết quả.

::: figure fig:l5-13-handfuls {fig=l5-13-handfuls width=1 alt="Biểu đồ cột về số hạt cườm đỏ trong một nắm thứ hai có 50 hạt, từ 4 đến 21. Các cột cao dần đến khoảng 15 trên 100 nắm ở 12 và 13 rồi lại thấp dần. Các cột từ 10 đến 16 màu sẫm. Một thang thứ hai ở trên cho ước lượng: 6 cho 371, 9 cho 259, 12 cho 199, 16 cho 152 và 20 cho 123."}
Mọi nắm thứ hai có 50 hạt từ một cái lọ 200 hạt cườm, 50 hạt màu đỏ, được đếm chính xác. Các cột sẫm dẫn đến một ước lượng giữa 150 và 250. Thang ở trên cho ước lượng Chapman.
:::

Nắm hay gặp nhất có 12 hạt đỏ và cho 199, gần với sự thật. Nó chỉ đến trong 15 trên 100 lần thử. Trong 80 trên 100 lần, ước lượng nằm giữa 150 và 250. Vậy cứ năm ước lượng thì có một cái trật hơn một phần tư.

Ít hơn 12 sáu hạt đỏ thì cho 371, và nhiều hơn sáu hạt thì cho 136. Vậy một khoảng trung thực dài hơn về phía trên.

## Những cái lọ nào khớp?

Bạn không biết cái lọ. Bạn biết một nắm tay. Vậy với mỗi cỡ lọ hãy hỏi: nó có thể cho ra nắm tay của tôi không?

Giả sử bạn có 12 hạt đỏ, và thử một cái lọ 500 hạt với 50 hạt đỏ. Ở đó bạn chờ đợi 5 hạt đỏ, và 12 hạt trở lên đến trong chưa tới 1 trên 100 nắm. Vậy cái lọ này không khớp. Quy tắc của chúng tôi được định trước: một cái lọ không khớp nếu một số đếm cao như của bạn, hoặc cao hơn, đến trong chưa tới 2,5 trên 100 nắm. Cũng như thế với một số đếm thấp như của bạn, hoặc thấp hơn.

| Số hạt đỏ trong tay | Ước lượng | Những cái lọ khớp |
| --- | --- | --- |
| 6 | 371 | 219 đến 1071 |
| 9 | 259 | 171 đến 560 |
| 12 | 199 | 141 đến 364 |
| 16 | 152 | 116 đến 241 |

Cả bốn khoảng đều chứa số thật 200, dù ước lượng đầu tiên lớn gần gấp đôi. Tập F4 gọi một khoảng như thế là [[confidence-interval>|khoảng tin cậy]]. Khi nhiều người mỗi người lấy một nắm và dùng quy tắc này, ít nhất 95 trên 100 khoảng của họ chứa sự thật. Bạn không biết khoảng của mình có nằm trong số đó không.

## Một công thức bỏ túi

Để dùng ngoài thực địa có một công thức ngắn cho [[standard-error>|sai số chuẩn]], tức khoảng cách thường gặp giữa một ước lượng và sự thật.

$$ S = \sqrt{\frac{(M+1)(C+1)(M-R)(C-R)}{(R+1)^2 (R+2)}} $$

$R$ đứng ba lần ở mẫu số: càng nhiều con có dấu trở lại thì $S$ càng nhỏ.

::: example ex:l5-13-standard-error (Mười hai hạt đỏ)
$$ S = \sqrt{\frac{51 \times 51 \times 38 \times 38}{13^2 \times 14}} = 39.8 $$

*Khoảng thô* đi hai sai số chuẩn về mỗi phía: $199.1 - 2 \times 39.8 = 119.5$ và $199.1 + 2 \times 39.8 = 278.7$.
:::

Nó có dùng được không? Với cái lọ của chúng ta, khoảng thô chứa số thật 200 trong 93 trên 100 nắm, còn những cái lọ khớp chứa nó trong 98 trên 100. Khoảng thô thất bại ở đầu trên, vì nó dài xuống bằng dài lên.

Làm nhiều hơn thì trật ít hơn. Đánh dấu 25 trên 200 hạt và lấy 25, thì độ trật thường gặp là 107. Với 50 và 50 nó là 45, và với 100 và 100 nó là 14.

::: simulation sim:l5-13-beads (Mười nghìn nắm tay) {sim=beads}
Chương trình đổ vào lọ 200 hạt, 50 hạt trong đó màu đỏ, và lấy nắm thứ hai gồm 50 hạt. Nó làm việc này 10 000 lần và mỗi lần tính ước lượng Chapman. Trung bình của mọi ước lượng là 199,7, và độ trật thường gặp là 44,5, đúng như phép đếm chính xác.

*Điều nó bỏ qua.* Không hạt nào sinh ra, chết đi, rời đi hay học cách tránh bàn tay.

*Điều nên thay đổi.* `-marked 10 -second 10` lấy những nắm nhỏ. Trung bình giảm còn khoảng 93, vì $10 + 10$ thấp hơn 200 rất nhiều. `-lost 0.2` cho một phần năm số dấu rơi mất, và trung bình tăng lên khoảng 250. Các nắm tay không cho thấy dấu hiệu nào của điều ấy.
:::

::: lab lab:l5-13-beads-in-a-jar (Hạt cườm trong lọ) {kind=home kit=kitchen hazard=1 minutes=60 days=1 replicates=3 people=none control="cùng cái lọ ấy mà không trộn: các hạt đậu có dấu nằm ở trên cùng"}
*Câu hỏi.* Một ước lượng từ hai nắm tay cách sự thật bao xa, và khoảng thô có chứa sự thật không?

*Dự đoán của bạn.* Trong 10 khoảng, bao nhiêu khoảng sẽ chứa nó?

::: safety
Đậu khô và hạt cườm có thể làm trẻ nhỏ ngạt thở. Để chúng xa trẻ dưới ba tuổi, và nhặt hết những hạt rơi. Không ăn đậu có vết bút.
:::

*Bạn cần.* Bộ dụng cụ 0, nhà bếp: một cái lọ không nhìn xuyên qua được, tối đa 300 hạt đậu khô hay hạt cườm cùng cỡ, một cây bút, giấy, và một người nữa.

*Các bước.*

1. Người kia bỏ vào lọ từ 120 đến 300 hạt đậu và viết con số lên một tờ giấy gấp lại. Bạn không được biết con số ấy.
2. Lấy ra 50 hạt, đánh dấu, bỏ lại và lắc mười giây.
3. Không nhìn, lấy ra 50 hạt và đếm hạt có dấu. Bỏ tất cả lại và lắc. Làm như thế mười lần.
4. Tính ước lượng Chapman và khoảng thô cho mỗi nắm.
5. Đối chứng: đặt mọi hạt có dấu lên trên cùng và không lắc. Lấy 50 hạt từ trên cùng.
6. Mở tờ giấy. Làm tất cả các bước ba lần, mỗi lần với một con số mới.

*Từ số đếm đến câu trả lời.* Ghi lại trung bình của mười ước lượng, số thấp nhất, số cao nhất, và bao nhiêu khoảng chứa số thật. Phép đếm chính xác của chúng tôi nói khoảng chín trên mười. Chưa ai làm bài thực hành này với bộ dụng cụ của chúng tôi.

*Điều gì có thể sai.* Ngón tay có thể nhận ra hạt đậu có dấu. Lắc quá ngắn thì chúng còn ở gần phía trên.

*Tiếp theo.* Sau khi đánh dấu, đổi 20 hạt đậu lấy 20 hạt trơn mới. Ước lượng dịch về phía nào?
:::

Trong mười phút bạn làm được các bước 1 đến 4 với một nắm.

::: check chk:l5-13-read-the-range
Bạn đánh dấu 50 hạt cườm, lấy 50 hạt và thấy 9 hạt đỏ. Một người bạn nói: "Vậy có 259 hạt, hơn kém vài hạt." Hãy viết một câu tốt hơn.
:::

Tất cả những điều này dựa vào một cái lọ công bằng. Cái lọ tiếp theo bị rò.
