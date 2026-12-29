---
title: Đường lên không phải là đường xuống
source: content/F5-mathematical-models-in-biology/07-switches/04-the-way-up-is-not-the-way-down.md
source_hash: "1e53755a"
translator: agent:f5-ch07
reviewed_by: ""
---

Hãy dùng một ngón tay đẩy công tắc đèn thật chậm. Trong một lúc không có gì xảy ra, rồi nó bật sang. Đẩy ngược lại thật chậm. Nó không bật ở cùng một điểm. Nó giữ quá điểm ấy và chỉ lật khi gần tới đầu bên kia.

Vi khuẩn cũng làm như vậy với một tín hiệu hoá học. Để thấy điều đó bằng con số, hãy lấy một vòng yếu hơn: mức trần bây giờ là $k = 95$ bản sao mỗi giờ, với $g = 0.5$ mỗi giờ và $K_\mathrm{half} = 100$ bản sao như trước. Khi đó $q = 95/50 = 1.9$, nhỏ hơn 2. Vậy khi không có tín hiệu, tế bào này chỉ có trạng thái rỗng.

## Đảo câu hỏi lại

Muốn tìm các trạng thái dừng cho một tín hiệu $s$ đã biết, bạn phải giải một phương trình bậc ba. Hãy hỏi ngược lại: *với tín hiệu nào thì tế bào dừng ở $x$ bản sao?* Khi dừng, tín hiệu phải lấp khoảng trống giữa lượng mất đi và lượng tạo ra:
$$ s = g\,x - \frac{k\,x^2}{K_\mathrm{half}^2 + x^2}. $$ {#eq:f5-07-gap}

Hai hàng được để lại cho bạn và chiếc máy tính bỏ túi.

| Số bản sao $x$ | Mất đi trong một giờ | Vòng tạo ra | Tín hiệu cần có |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 20 | 10 | 3,7 | 6,3 |
| 30 | 15 | 7,8 | 7,2 |
| 40 | 20 | 13,1 | 6,9 |
| 60 | 30 | 25,1 | |
| 80 | 40 | 37,1 | 2,9 |
| 95 | 47,5 | 45,1 | 2,4 |
| 120 | 60 | 56,1 | |
| 140 | 70 | 62,9 | 7,1 |
| 160 | 80 | 68,3 | 11,7 |

Hãy đọc cột cuối. Tín hiệu cần có tăng lên khoảng 7,2, rồi *giảm xuống* khoảng 2,4, rồi lại tăng. Với các tín hiệu từ 2,4 đến 7,2 bản sao mỗi giờ, tế bào có ba trạng thái dừng: hai trạng thái ổn định, và ở giữa là một trạng thái không ổn định. Ngoài khoảng này chỉ có một.

## Một chuyến đi sáu bước

::: mechanism mech:f5-07-walk (Một công tắc bị đẩy lên và trở về bằng đường khác)
@fig:f5-07-walk-strip vẽ đúng sáu thời điểm này. Lần nào tế bào cũng có đủ thời gian để về trạng thái dừng.

1. *Tín hiệu là 2.* Tế bào dừng ở 4 bản sao. Nó tắt.
2. *Tín hiệu là 6.* Tế bào ở 18 bản sao. Nó đã nhích lên theo nhánh dưới, và vẫn tắt.
3. *Tín hiệu là 8.* Nhánh dưới đã hết ở 7,2. Gần tế bào không còn trạng thái dừng nào, nên con số tăng cho tới khi gặp nhánh trên ở 144 bản sao. Tế bào bật.
4. *Tín hiệu trở lại 6.* Ở bước 2, tế bào tắt với tín hiệu này. Bây giờ nó ở 134 bản sao và vẫn bật.
5. *Tín hiệu là 3.* Tế bào ở 110 bản sao, vẫn bật.
6. *Tín hiệu là 2.* Nhánh trên đã hết ở 2,4. Con số giảm cho tới khi gặp nhánh dưới ở 4 bản sao. Tế bào tắt, và chuyến đi khép lại.

::: figure fig:f5-07-walk-strip {fig=f5-07-walk-strip width=1 alt="Sáu đồ thị nhỏ của số bản sao theo tín hiệu. Trong đồ thị nào cũng có cùng một đường cong: chạy sang phải ở dưới, gập về bên trái bằng đứt nét, rồi lại chạy sang phải ở trên. Một chấm đánh dấu tế bào. Nó ở dưới tại tín hiệu 2 và 6, nhảy lên trên tại 8, ở lại trên tại 6 và 3, và rơi xuống dưới tại 2."}
Chuyến đi của vòng yếu hơn, với số tự đặt. Đường nét liền là trạng thái ổn định, và đoạn đứt nét là không ổn định. Hãy so (b) với (d): cùng một tín hiệu và hai trạng thái.
:::
:::

::: definition def:f5-07-hysteresis (Hiện tượng trễ) {lean="none: a definition in words; no formal statement is made"}
**Hiện tượng trễ** là cách hành xử của một hệ có trạng thái phụ thuộc cả quá khứ lẫn điều kiện hiện tại. Một điều kiện được nâng lên từ từ rồi hạ xuống từ từ: hệ chuyển trạng thái ở một giá trị trên đường lên và ở một giá trị khác trên đường xuống.
:::

Định nghĩa này cần hai chữ *từ từ*. Bất kì hệ nào cần thời gian để đáp ứng đều chậm sau một thay đổi nhanh, dù có vòng hay không. Điều đó tạo ra một hiện tượng trễ giả [@scheffer2003]. Phép thử là chờ lâu hơn ở mỗi bước. Nếu hai đường tiến lại gần nhau, đó chỉ là sự chậm. Nếu chúng vẫn tách nhau dù bạn chờ bao lâu, đó là hiện tượng trễ.

## Vòng yếu và vòng mạnh

Hãy trở lại vòng của @sec:two-stable-states-of-a-switch với mức trần 125. Đặt nó vào @eq:f5-07-gap. Đường lên hết ở tín hiệu 5,2. Đường xuống sẽ hết ở khoảng $-14$, mà tín hiệu không thể ít hơn không có gì. Vậy tế bào này bật ở 5,2 và không bao giờ tắt. @fig:f5-07-weak-strong vẽ cả hai tế bào.

::: figure fig:f5-07-weak-strong {fig=f5-07-weak-strong width=1 alt="Hai đồ thị của số bản sao trong tế bào theo tín hiệu, từ âm 15 đến 12 bản sao mỗi giờ. Phần dưới không được tô xám và ghi không thể có. Phần a, vòng yếu: đường cong gập quay lại ở 7,2, với mũi tên đi lên, và ở 2,4, với mũi tên đi xuống. Phần b, vòng mạnh: nó quay lại ở 5,2, với mũi tên đi lên, và ở âm 14, trong phần tô xám."}
Hai độ mạnh của vòng. (a) Vòng yếu, $k = 95$, bật ở 7,2 và tắt ở 2,4. (b) Vòng mạnh, $k = 125$, bật ở 5,2. Đường về của nó nằm ở một tín hiệu dưới không, nên không có đường về.
:::

Điều này chia trí nhớ của tế bào thành hai loại. Với $q$ từ 1,54 đến 2, tế bào chỉ nhớ khi còn lại một tín hiệu yếu. Đó là nồng độ duy trì của Novick và Weiner: quá yếu để bật một tế bào, và đủ mạnh để giữ nó bật. Không có nó thì trí nhớ mất. Với $q$ trên 2, tế bào nhớ mà không cần tín hiệu nào. Dưới 1,54, đường cong không gập nữa, và tế bào đi theo tín hiệu như chuông cửa. (Con số 1,54 thuộc về số mũ 2. Một bài tập cho thấy nó từ đâu ra.)

## Phép thử trên vi khuẩn sống

::: evidence ev:f5-07-hysteresis (Vi khuẩn có chuyển trạng thái ở hai tín hiệu khác nhau không?)
*Câu hỏi.* Ở một tín hiệu vừa phải, trạng thái của các gene đường sữa có phụ thuộc quá khứ của vi khuẩn không?

*Phương pháp.* Năm 2004, Ertugrul Ozbudak và cộng sự quan sát những vi khuẩn có thêm một gene cho ánh sáng xanh lục, được đọc mỗi khi các gene đường sữa được đọc. Một nhóm bắt đầu ở trạng thái rỗng và một nhóm ở trạng thái đầy. Cả hai mọc trong 20 giờ trong những chất lỏng có nồng độ TMG cố định và không có glucose. Sau đó ánh sáng của khoảng 1 000 vi khuẩn riêng lẻ được đo ở mỗi chất lỏng [@ozbudak2004].

*Đối chứng.* Ở tín hiệu thấp và ở tín hiệu cao, hai nhóm phải khớp nhau. Đúng như vậy: dưới 3 phần triệu mol mỗi lít cả hai đều tắt, và trên 30 cả hai đều bật.

*Kết quả.* Từ 3 đến 30, quá khứ quyết định. Tín hiệu phải lên trên 30 mới bật được các vi khuẩn rỗng, và phải xuống dưới 3 mới tắt được các vi khuẩn đầy. Những vi khuẩn rỗng ở 20 giờ trong chất lỏng có nồng độ 18 đã thành một hỗn hợp của cả hai loại. Một vi khuẩn đầy sáng hơn một vi khuẩn rỗng trên 100 lần, và không thấy con nào ở giữa.

*Loại trừ.* Một tế bào đi theo tín hiệu bằng một đường cong dốc nhưng duy nhất.

*Còn bỏ ngỏ.* Hai ngưỡng ở đây là các tín hiệu mà sau 20 giờ còn chưa tới 5 phần trăm vi khuẩn ở trạng thái ban đầu. Nếu chờ lâu hơn, chúng có thể nằm gần nhau hơn.
:::

Sau đó các tác giả thử nguyên nhân bằng cách làm vòng yếu đi. Theo mô hình của họ, hai trạng thái phải biến mất khi protein ức chế làm lượng tạo ra giảm chưa tới chín lần. Ở vi khuẩn bình thường, con số ấy khoảng 170 lần. Ở mức 50 lần, vi khuẩn vẫn có hai trạng thái. Ở mức 5 lần, ánh sáng đi theo tín hiệu từng bước một. Một mô hình nói trước chỗ mà một hành vi chấm dứt thì chịu rủi ro lớn hơn một mô hình chỉ khớp với hành vi ấy.

Tất cả những điều này được thấy với TMG, thứ mà vi khuẩn không cắt được. Với lactose, người ta không thấy dấu hiệu nào của hai trạng thái. Một cách giải thích là tế bào đầy cũng phá huỷ lactose, và điều đó thêm một vòng âm tính vào vòng dương tính. Vấn đề này vẫn còn tranh luận [@santillan2008]. Vậy công tắc là có thật trong phòng thí nghiệm. Vi khuẩn dùng nó thường xuyên tới đâu trong một ống ruột thì chưa biết.

## Tự tay đi quanh vòng

::: lab lab:f5-07-walk-the-loop (Đưa một công tắc lên rồi xuống trên giấy) {kind=activity kit=kitchen hazard=0 minutes=50 days=1 replicates=2 people=none control="cùng chuyến đi với một vòng yếu tới mức đường cong không gập, ở đó đường lên và đường xuống phải khớp nhau"}
*Câu hỏi.* Một tế bào có vòng có trở về bằng chính đường nó đã đi không?

*Dự đoán của bạn.* Tín hiệu đi từ 0 đến 10 rồi về 0 theo từng bước 1. Hãy viết ra tín hiệu mà bạn nghĩ tế bào sẽ bật, và tín hiệu mà nó sẽ tắt.

::: safety
Không có gì trong bài này làm bạn bị thương. Nó cần giấy, bút chì và máy tính bỏ túi.
:::

*Bạn cần.* Bộ dụng cụ 0, nhà bếp: giấy kẻ ô, bút chì, máy tính bỏ túi và một đồng xu nhỏ.

*Các bước.*

1. Điền nốt hai hàng còn trống trong bảng của mục này, và thêm hàng cho 10 bản sao.
2. Vẽ tín hiệu theo chiều ngang, từ 0 đến 12, và số bản sao theo chiều dọc, từ 0 đến 160. Đánh dấu các điểm của bảng rồi vẽ một đường cong trơn qua chúng, từ dưới lên trên.
3. Đặt đồng xu lên đường cong ở tín hiệu 0. Đưa nó tới tín hiệu 1, 2, 3 và cứ thế đến 10. Ở mỗi tín hiệu, giữ nó trên đường cong, ở chỗ gần nhất dọc theo nhánh. Ở chỗ nhánh hết, đi thẳng lên cho tới khi bạn gặp lại đường cong. Ghi số bản sao ở mỗi tín hiệu.
4. Bây giờ hạ tín hiệu theo cùng các bước, xuống tới 0. Ở chỗ nhánh trên hết, đi thẳng xuống.
5. *Đối chứng.* Làm các bước 1 đến 4 với mức trần 60 bản sao mỗi giờ, khi đó $q = 1.2$. Dùng 0, 20, 40, 60, 80, 100, 120, 140 và 160 bản sao.

*Từ số đếm đến một đồ thị.* Vẽ số bản sao trên đường lên bằng chấm đầy và trên đường xuống bằng chấm rỗng, cả hai theo tín hiệu. Ở vòng yếu, hai hàng chấm khác nhau từ 3 đến 7. Ở đối chứng, mỗi chấm đầy nằm trên một chấm rỗng.

*Điều gì có thể sai.* Gần chỗ quay lại của đường cong, một sai lệch nhỏ của bút chì dời bước nhảy đi một bước. Hãy làm lại chuyến đi với một đường cong mới.

*Tiếp theo.* Chuyến đi giấu mất thời gian. Trong một bảng tính, hãy bắt đầu với 0 bản sao và cứ mỗi giờ cộng tín hiệu và lượng tạo ra, trừ lượng mất đi. Cho tế bào đối chứng chỉ hai giờ ở mỗi tín hiệu, và hai đường của nó cũng khác nhau. Chờ mười giờ ở mỗi tín hiệu, chúng lại khớp. Đó là hiện tượng trễ giả của một đáp ứng chậm.

*Dọn dẹp.* Không có gì phải dọn.
:::

::: check chk:f5-07-missing-rows
Hãy điền hai hàng còn thiếu của bảng, cho 60 và 120 bản sao. Trong hai trạng thái dừng này, bạn có thể tìm thấy trạng thái nào trong một bình, và không thể tìm thấy trạng thái nào?
:::

::: check chk:f5-07-three-cells
Ba tế bào có vòng yếu hơn đang ở trong tín hiệu 5. Trước đó, tế bào thứ nhất ở tín hiệu 1, tế bào thứ hai ở 9, và tế bào thứ ba ở 9 rồi ở 2. Lần nào chúng cũng có đủ thời gian để dừng. Tế bào nào đang bật?
:::
