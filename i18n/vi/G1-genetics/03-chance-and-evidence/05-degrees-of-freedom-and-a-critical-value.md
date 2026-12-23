---
title: Bậc tự do và một giá trị tới hạn
source: content/G1-genetics/03-chance-and-evidence/05-degrees-of-freedom-and-a-critical-value.md
source_hash: 0088437c
translator: agent:g1-c1-03
reviewed_by: ""
---

Một con số chi bình phương là một thước đo độ không khớp, nhưng 0,26 và 5,33 chẳng có nghĩa gì cho đến khi bạn biết cơ hội sẽ sinh ra cái gì. Nếu tỉ lệ đúng và chỉ cơ hội dịch số đếm, thì bản thân con số chi bình phương là một thứ ngẫu nhiên: lặp lại phép lai và bạn được một số đếm khác, và một chi bình phương khác. Các nhà thống kê đã tính ra chi bình phương ngẫu nhiên ấy trải ra như thế nào, và độ trải phụ thuộc vào một số nguyên, là bậc tự do. Cố định con số đó và bạn có thể nói một chi bình phương lớn đến đâu mà cơ hội sẽ cho, và bao nhiêu lần.

Bậc tự do đếm các số đếm lớp được tự do thay đổi một khi tổng số đã cố định. Giả sử một phép lai có $c$ lớp và bạn đã đếm được tất cả $N$ đời con. Các số đếm lớp không phải đều tự do: chúng phải cộng lại thành $N$. Vậy một khi bạn biết các số đếm ở $c - 1$ lớp đầu, lớp cuối đã được ấn định. Một số đếm bị buộc chặt, và $c - 1$ số đếm tự do.

::: definition def:degrees-of-freedom (Bậc tự do)
**Bậc tự do** của một phép kiểm định độ khớp là số các số đếm lớp được tự do thay đổi một khi tổng số đã cố định. Với một phép kiểm định một số đếm so với một tỉ lệ được nêu đầy đủ với $c$ lớp,
$$ \text{degrees of freedom} = c - 1. $$
Một phép lai hai lớp như ba trên một có một bậc tự do; một phép lai bốn lớp như 9 : 3 : 3 : 1 có ba.
:::

Có bậc tự do trong tay, độ trải của con số chi bình phương dưới giả thuyết không là một đường cong đã biết, một đường cong cho mỗi bậc tự do. @fig:g1-03-chisq-curves vẽ các đường cong cho một và ba bậc tự do. Cả hai nghiêng về trái, nên một chi bình phương nhỏ thì phổ biến và một chi bình phương lớn thì hiếm, đó là lí do một sự khớp gần là kết quả thường thấy của một tỉ lệ đúng. Càng nhiều lớp, và do đó càng nhiều bậc tự do, đường cong càng ngồi xa về phải. Nhiều lớp hơn cho nhiều chỗ hơn để một khoảng chênh xuất hiện, và do đó một chi bình phương lớn hơn ngay cả khi tỉ lệ đúng.

::: figure fig:g1-03-chisq-curves {fig=g1-03-chisq-curves width=0.95 alt="Hai đường cong chi bình phương trên một cặp trục. Trục ngang là giá trị chi bình phương từ 0 đến 12, trục đứng là mật độ cơ hội. Đường cong thứ nhất, cho một bậc tự do, là một đường liền rất cao gần không rồi tụt dốc đứng, ôm sát trục quá khoảng 4. Đường cong thứ hai, cho ba bậc tự do, là một đường nét đứt dâng từ không lên một ụ thấp gần 1 rồi tụt chậm, vẫn ở trên trục ở 8. Một đường đứng ở 3,84 cắt đường cong một bậc, và diện tích nhỏ bên phải nó được tô: đây là 5 phần trăm trên. Một đường đứng thứ hai ở 7,81 cắt đường cong ba bậc, và diện tích nhỏ bên phải nó cũng được tô như vậy. Các nhãn ghi 1 bậc tự do, 3 bậc tự do, và các giá trị tới hạn 5 phần trăm 3,84 và 7,81."}
Độ trải của con số chi bình phương khi tỉ lệ đúng, cho một và ba bậc tự do. Mỗi đường đứng là giá trị tới hạn mà chỉ 5 phần trăm số đếm vượt qua. Một chi bình phương ở bên trái đường của nó là một kết quả thông thường; một chi bình phương ở bên phải nằm trong 5 phần trăm hiếm.
:::

Giờ đến phán quyết. Hãy chọn một đường trên đường cong mà ở bên kia nó một chi bình phương được tính là quá lớn để đổ cho cơ hội. Đường thường dùng cắt bỏ 5 phần trăm lớn nhất của đường cong: giá trị chi bình phương mà một tỉ lệ đúng chỉ vượt qua một lần trong hai mươi số đếm. Giá trị đó là giá trị tới hạn, và nó chỉ phụ thuộc vào bậc tự do. Nếu chi bình phương của bạn nằm dưới giá trị tới hạn, số đếm là một số đếm thông thường cho một tỉ lệ đúng, và bạn không bác bỏ giả thuyết không. Nếu nó nằm trên, số đếm nằm trong 5 phần trăm hiếm, và bạn bác bỏ tỉ lệ. Đường 5 phần trăm là một quy ước, không phải một định luật tự nhiên; ý tưởng sâu hơn về xác suất đuôi đằng sau nó, giá trị p, thuộc về thống kê (Tập F4).

| Bậc tự do | Giá trị tới hạn ở 5 phần trăm |
| --- | --- |
| 1 | 3,84 |
| 2 | 5,99 |
| 3 | 7,81 |
| 4 | 9,49 |

Hãy áp bảng vào các số đếm đã được tính. Hạt trơn và nhăn của Mendel cho một chi bình phương 0,26 với một bậc tự do (@sec:when-does-a-count-fit). Giá trị tới hạn ở một bậc tự do là 3,84, và $0.26$ nằm xa dưới nó, nên số đếm là một kết quả thông thường cho một tỉ lệ ba trên một đúng: bạn không bác bỏ nó. 85 và 15 của người trồng cho một chi bình phương 5,33, cũng với một bậc tự do. Nó nằm trên 3,84, trong 5 phần trăm hiếm, nên bạn bác bỏ ba trên một cho số đếm đó. Đây là câu trả lời cho tiên đoán thứ nhất của bạn: khoảng chênh mười trong một trăm là quá lớn để đổ cho cơ hội, và lí thuyết ba trên một không hợp với số đếm của người trồng.

Phép lai bốn lớp đặt mọi bước lại với nhau, bậc tự do và tất cả.

::: example ex:g1-03-chisq-dihybrid (Một phép kiểm định chi bình phương đầy đủ cho một phép lai chín trên ba trên ba trên một)
Phép lai hai gene của Mendel cho 556 hạt: 315 hạt trơn vàng, 108 hạt trơn xanh, 101 hạt nhăn vàng và 32 hạt nhăn xanh [@mendel1866]. Số đếm có hợp với 9 : 3 : 3 : 1 không?

*Giả thuyết không.* Các hạt theo 9 : 3 : 3 : 1, và mọi khoảng chênh là cơ hội.

*Số lượng kì vọng* (@sec:expected-numbers): 312,75, 104,25, 104,25 và 34,75.

*Con số chi bình phương.* Ghép mỗi số đếm với số lượng kì vọng của lớp nó, bình phương khoảng chênh, chia cho số lượng kì vọng, và cộng:
$$ \frac{(315 - 312.75)^{2}}{312.75} + \frac{(108 - 104.25)^{2}}{104.25} + \frac{(101 - 104.25)^{2}}{104.25} + \frac{(32 - 34.75)^{2}}{34.75} = 0.016 + 0.135 + 0.101 + 0.218 = 0.47. $$

*Bậc tự do.* Bốn lớp, nên $4 - 1 = 3$.

*Phán quyết.* Giá trị tới hạn ở ba bậc tự do là 7,81, và $0.47$ nằm xa dưới nó. Số đếm là một kết quả thông thường cho một tỉ lệ 9 : 3 : 3 : 1 đúng, nên bạn không bác bỏ nó. Sự khớp tốt. @fig:g1-03-chisq-worked cho thấy bốn số đếm cạnh các số lượng kì vọng của chúng.
:::

::: figure fig:g1-03-chisq-worked {fig=g1-03-chisq-worked width=0.95 alt="Một biểu đồ cột nhóm với bốn nhãn lớp dọc theo đáy: trơn vàng, trơn xanh, nhăn vàng, nhăn xanh. Với mỗi lớp hai cột đứng cạnh nhau, số đếm quan sát và số lượng kì vọng. Trơn vàng: 315 quan sát so với 312,75 kì vọng, gần bằng nhau và là cặp cao hơn hẳn. Trơn xanh: 108 so với 104,25. Nhăn vàng: 101 so với 104,25. Nhăn xanh: 32 so với 34,75, là cặp thấp nhất. Ở mỗi lớp hai cột gần như cùng độ cao, với cột quan sát màu nhấn và cột kì vọng màu xám. Một ghi chú ghi quan sát và kì vọng gần nhau ở mọi lớp, chi bình phương 0,47 trên 3 bậc tự do."}
Số đếm bốn lớp của Mendel cạnh các con số mà 9 : 3 : 3 : 1 tiên đoán. Ở mỗi lớp cột quan sát và cột kì vọng gần ngang nhau, đó là lí do con số chi bình phương nhỏ. Mắt và phép kiểm định đồng thuận: số đếm hợp với tỉ lệ.
:::

Một lời về các giới hạn của phép kiểm định. Phép kiểm định chi bình phương dành cho các số đếm những vật nguyên vẹn trong các lớp riêng rẽ, chứ không dành cho các đại lượng đo được như khối lượng hay chiều dài. Nó cần số lượng kì vọng trong mỗi lớp đủ lớn một cách hợp lí, khoảng năm hoặc hơn, nếu không đường cong là một chỉ dẫn tồi. Một phép lai với một lớp tí hon cần một tổng số lớn hơn hoặc một phép kiểm định khác. Và một số đếm vượt qua phép kiểm định thì chưa chứng minh được tỉ lệ. Nó chỉ không đưa ra được lí do để bác bỏ, một khẳng định yếu hơn và trung thực hơn. Mục tiếp theo cho thấy điều gì xảy ra khi một sự khớp không chỉ là tốt, mà quá tốt.

Trước đó, hãy chạy toàn bộ phép kiểm định bằng chính tay bạn. Bạn không cần một cái cây: hai đồng xu làm nên một phép lai ba trên một, vì hai mặt sấp cùng nhau có cơ hội một phần tư, đúng bằng cơ hội của một hạt lặn.

::: lab lab:g1-03-coins-and-chisq (Kiểm định một tỉ lệ bằng đồng xu, và thấy chi bình phương phát hiện một thiên lệch) {kind=home kit=kitchen hazard=1 minutes=45 days=1 replicates=3 people=none control="một lượt chạy với các đồng xu công bằng, mà số đếm nên vượt qua phép kiểm định, đặt cạnh một lượt chạy với một đồng xu đã gia trọng, mà số đếm nên trượt"}
*Câu hỏi.* Một lượt tung xu có hợp với tỉ lệ ba trên một mà nó phải theo không, và phép kiểm định chi bình phương có nhận ra khi bạn gia trọng một đồng xu để tỉ lệ sai đi không?

*Tiên đoán của bạn.* Trước khi bắt đầu, hãy viết ra "cả hai sấp" trong 100 lần tung mà bạn mong đợi đến gần 25 đến mức nào. Rồi viết liệu bạn có nghĩ một đồng xu bị gia trọng nhẹ sẽ cho một chi bình phương trên hay dưới giá trị tới hạn 3,84.

::: safety
Đồng xu và đất nặn thì nhỏ và phải được giữ xa trẻ nhỏ, vốn có thể cho vào miệng. Hãy nhặt bất kì đồng xu nào rơi xuống. Rửa tay khi bạn làm xong.
:::

*Bạn cần.* Bộ 0, nhà bếp: hai đồng xu cùng loại, một mẩu đất nặn nhỏ hoặc keo dính, một cây bút và giấy. Một đồng xu thứ ba thì hữu ích cho lượt chạy thứ hai.

*Các bước.*

1. Tung hai đồng xu cùng nhau 100 lần. Mỗi lần tung đứng cho một hạt: hai mặt sấp cùng nhau là dạng lặn, bất kì thứ gì khác là dạng trội. Ghi lại hai số đếm. Chúng nên đến gần 25 và 75.
2. Tính các số lượng kì vọng cho ba trên một trong 100 lần tung, là 25 và 75, và tính con số chi bình phương theo công thức của @sec:when-does-a-count-fit. Có một bậc tự do.
3. So sánh chi bình phương của bạn với giá trị tới hạn 3,84 từ bảng. Hầu hết các lượt công bằng rơi dưới nó và vượt qua.
4. Để làm đối chứng, giờ hãy gia trọng một đồng xu: ấn một lớp đất mỏng lên một mặt để mặt đó ngả lên trên hơi thường xuyên hơn. Lặp lại 100 lần tung và chi bình phương với đồng xu gia trọng thế chỗ một đồng công bằng.
5. Lặp lại toàn bộ ba lần, để bạn thấy bản thân chi bình phương nhảy nhót từ lượt sang lượt như thế nào ngay cả với các đồng xu công bằng.

*Từ các lần tung đến một phép kiểm định.* Các lượt công bằng cho thấy sự trải thông thường của một tỉ lệ đúng: chi bình phương đổi từ lượt sang lượt, và thường, nhưng không phải lúc nào, ở dưới 3,84. Khoảng một lượt công bằng trong hai mươi sẽ vượt giá trị tới hạn vì cơ hội, đó là quy ước 5 phần trăm được hiện thực. Các lượt gia trọng cho thấy phép kiểm định đang làm việc. Một thiên lệch bền đẩy "cả hai sấp" ra xa 25, khoảng chênh lớn lên, và chi bình phương leo trên 3,84 ngày một thường xuyên hơn khi bạn gia trọng đồng xu mạnh hơn.

*Điều gì có thể sai.* Một đồng xu bị quay hay trượt thay vì tung có thể thiên về một mặt mà chẳng cần đất nào, nên hãy tung cùng một kiểu mỗi lần. Quá ít đất chẳng đổi gì bạn có thể thấy trong 100 lần tung, vì độ trải nhị thức che giấu một thiên lệch nhỏ. Một tổng số lớn hơn, chẳng hạn 400 lần tung, tìm ra một thiên lệch nhỏ hơn. Đây là bài học rằng một số đếm lớn hơn kiểm định một tỉ lệ với sức mạnh hơn.

*Dọn dẹp.* Bóc đất khỏi đồng xu và cất mọi thứ đi. Rửa tay.

*Tiếp theo.* Dùng ba đồng xu một lúc cho một tỉ lệ khác, hoặc tung bốn đồng xu và kiểm định khuôn mẫu 9 : 3 : 3 : 1 bằng cách đọc hai cặp như hai gene. Đếm xem, qua hai mươi lượt công bằng, chi bình phương vượt 3,84 bao nhiêu lần, và so sánh với một-trong-hai-mươi mà đường 5 phần trăm tiên đoán.
:::

::: check chk:g1-03-why-c-minus-one
Một phép lai có bốn lớp. Vì sao có ba bậc tự do chứ không phải bốn? Hãy giải thích việc một số đếm lớp bị cố định một khi các lớp khác đã biết nghĩa là gì.
:::

::: check chk:g1-03-use-the-table
Một phép lai ba trên một cho một chi bình phương 2,1. Nó có bao nhiêu bậc tự do, giá trị tới hạn là bao nhiêu, và bạn bác bỏ tỉ lệ hay không?
:::

::: check chk:g1-03-pass-not-prove
Một số đếm vượt qua phép kiểm định chi bình phương cho một tỉ lệ 9 : 3 : 3 : 1. Vì sao nói phép kiểm định đã chứng minh tỉ lệ là đúng là sai? Phép kiểm định đã cho thấy điều gì?
:::
