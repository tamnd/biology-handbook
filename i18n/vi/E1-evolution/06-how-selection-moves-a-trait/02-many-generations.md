---
title: Nhiều thế hệ
source: content/E1-evolution/06-how-selection-moves-a-trait/02-many-generations.md
source_hash: 8d041200
translator: agent:e1-ch06
reviewed_by: ""
---

Mọt bột đỏ *Tribolium castaneum* sống trọn đời trong bột, nên một cái lọ trên kệ chứa cả một quần thể. Năm 1970, Peter Dawson dùng loài mọt này để theo dõi một allele gây chết [@dawson1970]. Con mọt có hai bản sao của nó chết trước khi sinh sản. Con mọt có một bản sao sống và sinh sản như mọi con khác. Đó là một allele lặn gây chết.

Dawson bắt đầu với những con mọt đều có một bản sao. Vậy tỉ lệ của allele gây chết lúc đầu là một nửa, mức cao nhất có thể có ở những con trưởng thành còn sống. Bạn chờ đợi điều gì: một kết thúc nhanh hay chậm?

## Lúc đầu nhanh, về sau chậm

Gọi allele bình thường là $A$ và allele gây chết là $a$. Các giá trị thích nghi là $w_{11} = w_{12} = 1$ và $w_{22} = 0$. Hãy theo dấu các bản sao bằng tay một lần nữa, với 400 con mọt mới nở và $q = 1/2$.

| Bước | $AA$ | $Aa$ | $aa$ | Tỉ lệ của $a$ |
| --- | --- | --- | --- | --- |
| mới nở, thế hệ 1 | 100 | 200 | 100 | 1/2 |
| trưởng thành, thế hệ 1 | 100 | 200 | 0 | 200 trên 600, tức 1/3 |

Tỉ lệ giảm từ 1/2 xuống 1/3. Hãy làm như vậy với 1/3, bạn được 1/4, rồi 1/5. Ở đây có một quy luật: viết tỉ lệ dưới dạng một chia cho một số, thì số đó tăng thêm 1 sau mỗi thế hệ. Công thức của mục trước cho quy luật này với tỉ lệ bất kì. Với các giá trị thích nghi trên, tỉ lệ mới là $q/(1 + q)$, và sau $t$ thế hệ nó là
$$ q_t = \frac{q_0}{1 + t\,q_0}, $$ {#eq:e1-06-lethal-share}
trong đó $q_0$ là tỉ lệ lúc đầu. Số 0 nhỏ dưới một chữ cái nghĩa là "lúc đầu", và chữ $t$ nhỏ nghĩa là "sau $t$ thế hệ".

::: example ex:e1-06-one-in-hundred (Bao lâu thì còn một bản sao trong một trăm?)
Một allele lặn gây chết bắt đầu ở $q_0 = 0.5$. Sau $t = 98$ thế hệ, tỉ lệ của nó là
$$ q_t = \frac{q_0}{1 + t\,q_0} = 0.01. $$
Vậy sau 98 thế hệ còn lại một bản sao trong một trăm. Mười thế hệ đầu đưa tỉ lệ từ 1/2 xuống 1/12. Để đi từ một phần trăm xuống một phần nghìn phải mất thêm 900 thế hệ, vì số dưới gạch phân số mỗi lần chỉ tăng thêm 1.
:::

Điều đó trả lời câu hỏi thứ nhất trong phần tiên đoán của bạn: khoảng 100 thế hệ, dù allele này làm chết mọi con mọt có hai bản sao.

@fig:e1-06-many-generations vẽ quy luật này thành một đường cong, cùng với các số đếm từ mọt sống.

::: evidence ev:e1-06-beetles (Một allele gây chết có theo quy luật không?)
*Câu hỏi.* Ở mọt sống, tỉ lệ của một allele lặn gây chết có giảm như công thức nói không, nhanh lúc đầu rồi ngày càng chậm?

*Phương pháp.* Dawson lập hai quần thể *Tribolium castaneum* từ những con mọt mang một bản sao gây chết, và theo dõi các allele trong 12 thế hệ [@dawson1970].

*Đối chứng.* Quần thể thứ hai là phép kiểm tra cho quần thể thứ nhất: cùng điểm xuất phát, cùng thức ăn, khác những con mọt. Bản thân quy luật được định trước và không có con số nào để chỉnh, nên nó có thể sai.

*Kết quả.* Tỉ lệ của allele bình thường tăng từ 0,50 lên 0,65 và 0,70 ở thế hệ đầu, trong khi quy luật cho 0,67. Sau 12 thế hệ nó là 0,92 và 0,93, và quy luật cho 0,93 [@tobler2022].

*Loại trừ.* Nó loại trừ một sự mất đi đều đặn với cùng một lượng ở mỗi thế hệ, vì như thế allele đã hết sau ba thế hệ. Nó cũng loại trừ việc mọt có một bản sao bị hại nặng đến mức nhìn thấy được ở đây, vì khi đó allele đã mất nhanh hơn.

*Còn bỏ ngỏ.* Các điểm nằm tản quanh đường cong, và hai quần thể là ít. Chương 7 giải thích vì sao các quần thể nhỏ lại tản mát.
:::

::: figure fig:e1-06-many-generations {fig=e1-06-many-generations width=1 alt="Hai đồ thị. Đồ thị a: tỉ lệ của allele gây chết theo thế hệ từ 0 đến 12. Một đường cong trơn giảm từ 0,5 xuống khoảng 0,07 và thoải dần; hai bộ điểm, đặc và rỗng, nằm gần đường này. Đồ thị b: tỉ lệ của một allele có lợi theo thế hệ từ 0 đến 1200, bắt đầu từ 0,01 với giá trị thích nghi tăng một phần mười. Allele trội tăng trong một trăm thế hệ đầu rồi nhích dần về 1. Allele lặn ở gần 0 suốt khoảng chín trăm thế hệ rồi tăng dốc."}
Hai cách mà dạng của một đường cong phụ thuộc vào thể dị hợp. (a) Mọt của Dawson [@dawson1970; @tobler2022]. Đường cong là quy luật, các điểm đặc và rỗng là hai quần thể. (b) Một allele có lợi làm giá trị thích nghi tăng một phần mười và bắt đầu ở một bản sao trong một trăm, tính từ công thức của @prop:e1-06-allele-change.
:::

## Ẩn trong thể dị hợp

Vì sao đoạn cuối lại lâu đến thế? Chọn lọc tác động lên con mọt, không phải lên allele. Ở tỉ lệ $q = 0.01$, trong 10 000 con mọt chỉ có một con mang hai bản sao gây chết, vì $0.01 \times 0.01 = 0.0001$. Nhưng khoảng 200 trong 10 000 con mang một bản sao. Chúng sống tốt như mọi con khác, và allele đi tiếp bên trong chúng. Trong mọi bản sao gây chết, cứ 100 bản thì 99 bản nằm trong những thể mang như vậy, ngoài tầm với của chọn lọc.

Lí lẽ ấy cũng dùng được cho một allele có lợi, và đồ thị bên phải của @fig:e1-06-many-generations cho thấy cả hai trường hợp. Giả sử một allele mới $A$ làm giá trị thích nghi tăng một phần mười và bắt đầu ở một bản sao trong một trăm.

- Nếu $A$ trội, một bản sao là đủ để hưởng lợi. Allele này vượt mức một nửa sau 59 thế hệ. Sau đó nó chậm lại, vì những bản sao cuối cùng của allele kém hơn ẩn trong thể dị hợp.
- Nếu $A$ lặn, chỉ những con chuột hay con mọt có hai bản sao mới hưởng lợi, và lúc đầu chúng chỉ là 1 trong 10 000. Allele này cần 1031 thế hệ để vượt mức một nửa, rồi sau đó đi nhanh đến cuối.

Vậy "chọn lọc diễn ra nhanh đến đâu?" không có một câu trả lời duy nhất. Nó phụ thuộc vào độ lớn của lợi thế, vào tỉ lệ ở lúc đó, và vào thể dị hợp.

## Thử với hạt đậu

::: lab lab:e1-06-beans-in-a-cup (Một allele gây chết trong một cốc đậu) {kind=home kit=kitchen hazard=1 minutes=75 days=1 replicates=3 people=none organisms="phaseolus-vulgaris" control="một cốc thứ hai có cùng điểm xuất phát, trong đó không cặp nào bị loại ra"}
*Câu hỏi.* Một allele lặn gây chết có giảm từ 1/2 xuống 1/3, 1/4 và 1/5 không, và sự ngẫu nhiên đẩy nó lệch khỏi con đường đó bao nhiêu?

*Tiên đoán của bạn.* Hãy viết ra tỉ lệ mà bạn chờ đợi sau mỗi thế hệ trong ba thế hệ, ở cốc có chọn lọc và ở cốc không có chọn lọc.

::: safety
Đậu khô chưa phải là thức ăn cho đến khi được nấu chín. Đừng ăn hay nếm đậu sống, vì một số loại có thể làm bạn bị bệnh. Hãy để đậu xa trẻ nhỏ, vì các em có thể cho vào miệng, mũi hay tai. Hãy nhặt những hạt đậu rơi, vì chúng lăn dưới chân. Rửa tay khi làm xong.
:::

*Bạn cần.* Bộ dụng cụ 0, nhà bếp: khoảng 100 hạt đậu khô sẫm màu và 100 hạt nhạt màu cùng cỡ, hai cái cốc không nhìn xuyên qua được, giấy và bút.

*Các bước.*

1. Cho 50 hạt sẫm và 50 hạt nhạt vào mỗi cốc. Hạt sẫm là allele bình thường, hạt nhạt là allele gây chết. Ghi "chọn lọc" lên một cốc và "đối chứng" lên cốc kia.
2. Lắc cốc chọn lọc. Không nhìn, rút ra hai hạt. Cặp này là một con mọt mới nở. Ghi lại sẫm-sẫm, sẫm-nhạt hoặc nhạt-nhạt, rồi bỏ cả hai hạt trở lại.
3. Lặp lại cho đến khi bạn có 20 con mọt mới nở.
4. Gạch bỏ mọi cặp nhạt-nhạt. Chúng đã chết. Trong số còn lại, đếm các bản sao nhạt và chia cho tổng số bản sao. Đó là tỉ lệ mới.
5. Thay đậu trong cốc sao cho cốc lại có 100 hạt với tỉ lệ hạt nhạt mới, làm tròn đến hạt gần nhất.
6. Làm các bước 2 đến 5 với cốc đối chứng, nhưng không gạch bỏ gì.
7. Tiếp tục trong ba thế hệ. Rồi bắt đầu lại từ bước 1 cho đến khi bạn có ba lượt đầy đủ của mỗi cốc.

| Thế hệ | Chọn lọc, lượt 1 đến 3 | Quy luật | Đối chứng, lượt 1 đến 3 | Quy luật |
| --- | --- | --- | --- | --- |
| 0 | 0,50 | 0,50 | 0,50 | 0,50 |
| 1 | | 0,33 | | 0,50 |
| 2 | | 0,25 | | 0,50 |
| 3 | | 0,20 | | 0,50 |

*Từ số đếm đến câu trả lời.* Lấy trung bình của ba lượt cho mỗi thế hệ và vẽ nó cùng với quy luật. Cốc đối chứng cho thấy sự ngẫu nhiên làm tỉ lệ dịch đi bao xa khi không có gì chọn lọc. Khoảng cách giữa hai cốc lớn hơn nhiều so với sự dao động của cốc đối chứng là tác động của chọn lọc.

*Điều gì có thể sai.* Nếu hạt nhạt nhỏ hơn, ngón tay bạn có thể phân biệt được. Nếu bạn không bỏ cặp hạt trở lại, cốc sẽ thay đổi trong lúc bạn rút. Với 20 cặp, sự ngẫu nhiên làm tỉ lệ dịch đi vài điểm phần trăm, nên một lượt có thể lệch khỏi quy luật chừng ấy.

*Dọn dẹp.* Cất đậu lại vào túi để nấu ăn, và rửa tay.

*Tiếp theo.* Hãy gạch bỏ cả các cặp sẫm-sẫm lẫn các cặp nhạt-nhạt. Cốc sẽ đi về tỉ lệ nào? Mục sau cho bạn biết cần chờ đợi điều gì.
:::

::: check chk:e1-06-lethal-from-tenth
Một allele lặn gây chết có tỉ lệ 1/10 ở những con trưởng thành. Tỉ lệ của nó là bao nhiêu sau một thế hệ, sau năm thế hệ và sau mười thế hệ?
:::

::: check chk:e1-06-dominant-lethal
Một allele trội làm chết mọi cá thể mang nó trước khi chúng sinh sản. Cần bao nhiêu thế hệ chọn lọc để loại nó? Vì sao câu trả lời khác xa trường hợp những con mọt?
:::
