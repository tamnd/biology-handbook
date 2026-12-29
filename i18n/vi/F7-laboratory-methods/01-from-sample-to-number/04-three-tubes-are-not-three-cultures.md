---
title: Ba ống không phải là ba mẻ cấy
source: content/F7-laboratory-methods/01-from-sample-to-number/04-three-tubes-are-not-three-cultures.md
source_hash: "134ef3f9"
translator: agent:f7-ch01
reviewed_by: ""
---

Đây là hai đồ thị về cùng một thứ nấm men ở 25 °C. Trong một đồ thị, ba chấm nằm chồng lên nhau. Trong đồ thị kia, chúng nằm cách xa nhau. Cả hai đều do những người trung thực vẽ, và dưới mỗi cái đều ghi: n = 3.

## Một bảng, hai đồ thị

Sau cả hai đồ thị trong @fig:f7-01-same-data là một bảng số đặt ra, X chia cho Pgk1. Có người đã đọc dịch chiết của mỗi mẻ cấy ba lần, trên ba làn.

| Mẻ cấy | Lần đọc thứ nhất | Thứ hai | Thứ ba | Trung bình |
| --- | --- | --- | --- | --- |
| 25 °C, thứ nhất | 1,00 | 0,98 | 1,02 | 1,00 |
| 25 °C, thứ hai | 0,80 | 0,79 | 0,81 | 0,80 |
| 25 °C, thứ ba | 1,20 | 1,22 | 1,18 | 1,20 |
| 37 °C, thứ nhất | 2,68 | 2,73 | 2,69 | 2,70 |
| 37 °C, thứ hai | 3,42 | 3,36 | 3,42 | 3,40 |
| 37 °C, thứ ba | 2,90 | 2,94 | 2,86 | 2,90 |

Hãy đọc *dọc theo* một hàng. Các giá trị hầu như không khác nhau: 1,00, 0,98, 1,02. Độ tản này đến từ những bước cuối: cái giọt, cái làn và cái máy ảnh. Bây giờ hãy đọc *từ trên xuống* trong một cột. Các giá trị khác nhau tới một phần năm và hơn thế. Độ tản này đến từ nấm men: ba bình không bao giờ giống hệt nhau.

::: figure fig:f7-01-same-data {fig=f7-01-same-data width=1 alt="Hai đồ thị có cùng trục đứng, X chia cho Pgk1 từ 0 đến 4. Hình a, một bình được đọc ba lần: ba điểm sát nhau ở 1,0 cho 25 độ và ba điểm ở 2,7 cho 37 độ, với các thanh rất ngắn. Hình b, ba bình: các điểm ở 1,0, 0,8 và 1,2, và ở 2,7, 3,4 và 2,9, với các thanh 0,20 và 0,36."}
Hai đồ thị từ một bảng, dưới mỗi cái đều ghi n = 3. (a) Bình thứ nhất của mỗi loại, đọc ba lần. (b) Ba bình của mỗi loại, mỗi điểm là trung bình của các lần đọc bình ấy. Các thanh là độ lệch chuẩn. Ví dụ với số đặt ra.
:::

Đồ thị (a) trông đẹp hơn mà nói được ít hơn. Các thanh của nó trả lời "tôi đọc một dịch chiết này tốt đến đâu?" Tấm áp phích thì nói về nấm men, và chỉ các thanh của (b) trả lời "các bình nấm men khác nhau bao nhiêu?"

Chương 4 của Tập F4 đã đưa ra quy tắc. [[experimental-unit|Đơn vị thí nghiệm]] là cái nhận sự xử lí một cách riêng rẽ, ở đây là cái bình. Các lần đọc một bình là lần lặp kĩ thuật, còn các bình là lần lặp sinh học. Đếm các lần đọc như thể chúng là các bình thì gọi là [[pseudoreplication|giả lặp]]. Một bài hướng dẫn ngắn cho các nhà sinh học tế bào nói điều ấy còn ngắn gọn hơn: "với các lần lặp kĩ thuật, n = 1" [@cumming2007].

## Đếm sai làm gì với một thanh

::: example ex:f7-01-nine-is-not-nine (Chín lần đọc, và cái sai số chuẩn nhầm)
*Ví dụ với số đặt ra.* Hãy lấy chín lần đọc ở 25 °C và quên rằng chúng đến từ bình nào. Độ lệch chuẩn của chúng là 0,174. Với n là chín, sai số chuẩn sẽ là $0.174/\sqrt{9} = 0.058$.

Bây giờ hãy lấy ba bình. Độ lệch chuẩn của các trung bình của chúng là 0,20, và với n là ba thì sai số chuẩn là $0.20/\sqrt{3} = 0.115$.

Thanh nhầm chỉ dài bằng một nửa thanh đúng. Sáu con số thừa đến từ những bình đã có trong bảng, nên chúng không kể thêm điều gì mới về các bình.
:::

Vì sao công thức không nhận ra? Nó giả định rằng mỗi con số là một lần rút mới, mà lần đọc thứ hai của một bình gần như là bản sao của lần thứ nhất.

## Có chín làn để tiêu

Bạn có chỗ cho chín làn ở mỗi nhiệt độ. Bạn sẽ lấy chín bình, hay ba bình mà mỗi bình đọc ba lần?

Ở đây độ tản của một trung bình có hai phần. Chương 8 của Tập F4 đã chỉ ra rằng phương sai của một trung bình bằng phương sai chia cho số giá trị. Các bình mang đến một phương sai, chia cho số bình. Các lần đọc mang đến một phương sai nữa, chia cho số của tất cả các lần đọc.

::: example ex:f7-01-spend-nine-lanes (Thêm bình hay thêm lần đọc?)
*Ví dụ với số đặt ra, gần với các số trong bảng.* Các bình khác nhau với độ lệch chuẩn 0,20, còn các lần đọc một bình thì với 0,02. Hãy tính sai số chuẩn của trung bình cho ba kế hoạch.

*Ba bình, mỗi bình đọc một lần.*
$$ \sqrt{0.20^2/3 + 0.02^2/3} = 0.1160 $$

*Ba bình, mỗi bình đọc ba lần,* vậy là chín làn:
$$ \sqrt{0.20^2/3 + 0.02^2/9} = 0.1157 $$

*Chín bình, mỗi bình đọc một lần,* cũng chín làn:
$$ \sqrt{0.20^2/9 + 0.02^2/9} = 0.0670 $$

*Hãy đọc câu trả lời.* Thêm sáu làn với cùng các bình ấy chỉ đổi chữ số có nghĩa thứ ba. Thêm sáu bình cắt sai số đi gần một nửa. Hãy lặp lại cái bước mang đến độ tản.
:::

Vậy các lần đọc từ một ống là vô ích sao? Không. Chúng cho biết bản gel của bạn có tốt không, và lần đọc thứ hai bắt được một sơ suất, chẳng hạn một làn có bọt khí. Vậy hãy lặp lại lần đọc khi bạn ngờ lần đọc, và lấy trung bình của các lần đọc *trước khi* đếm số bình.

## Làm thử với một lọ gạo

::: lab lab:f7-01-rice-and-beans (Một lọ, ba lần xúc, ba lần đếm) {kind=home kit=kitchen adult=false hazard=0 minutes=30 days=1 replicates=3 control="một cốc mà một người bạn đã đếm sẵn vào đó một số hạt đậu biết trước, và bạn cũng đếm nhanh theo cùng một cách" people=none organisms=""}
*Câu hỏi.* Bạn muốn biết có bao nhiêu hạt đậu trong một cốc hỗn hợp. Độ tản đến từ việc xúc hay từ việc đếm?

*Bạn cần* một cái lọ có nắp, khoảng nửa kilôgam gạo, 200 hạt đậu khô cùng một loại, một cái cốc, bốn cái đĩa, đồng hồ, giấy và một người bạn.

1. Cho gạo và đậu vào lọ, đậy nắp rồi lật lọ hai mươi lần.
2. Xúc một cốc gạt bằng miệng đổ ra đĩa thứ nhất. Rồi xúc cốc thứ hai và thứ ba ra hai đĩa tiếp theo.
3. Đối chứng là đĩa thứ tư. Bạn của bạn đếm một số hạt đậu, viết con số lên một mẩu giấy rồi giấu đi, và trộn số đậu ấy với một cốc gạo không.
4. Dàn phẳng từng đĩa. Nhìn một đĩa trong mười giây, đếm đậu cố cho đúng mà không chạm vào, rồi ghi con số lại.
5. Đi hết một vòng bốn đĩa, ba lần như vậy. Người bạn ghi chép, và không nói cho bạn biết các con số trước đó.
6. Cuối cùng nhặt hết đậu ra khỏi từng đĩa và đếm chậm rãi. Rồi mở mẩu giấy.

*Hãy nhìn kết quả.* Ba lần đếm cùng một đĩa cách nhau bao xa, và ba lần xúc cách nhau bao xa? Bây giờ hãy nhìn đĩa thứ tư. Nếu lần nào bạn đếm nhanh cũng ra ít hơn con số trên mẩu giấy thì không sự lặp lại nào nói cho bạn biết điều đó: bạn bỏ sót những hạt đậu nằm dưới gạo.

*Vì sao là ba.* Ba lần xúc và ba lần đếm làm thành chín lần đếm nhanh, và mắt đã mỏi thì đếm kém.

::: safety
Đậu khô không phải để ăn sống. Hãy để các đĩa xa trẻ nhỏ, vì các em có thể cho đậu vào miệng hay vào mũi. Khi xong hãy quét sàn, vì người ta dễ trượt chân trên hạt đậu.
:::
:::

Bạn nên chờ đợi điều gì? Nếu mỗi cốc có khoảng 20 hạt đậu thì chỉ riêng ngẫu nhiên đã làm chúng khác nhau bốn năm hạt. Độ tản của những số đếm như vậy gần bằng căn bậc hai của trung bình, và bạn sẽ gặp căn bậc hai này ở mục sau.

::: check chk:f7-01-what-is-n
Một sinh viên nuôi một bình ở 25 °C và một bình ở 37 °C. Từ mỗi bình người ấy lấy ba mẫu, mở tế bào của từng mẫu riêng rẽ, và chạy mỗi mẫu trên hai làn. Chú thích viết: "n = 6". Với câu "hơi ấm làm X trong nấm men tăng" thì n là bao nhiêu? Người sinh viên có thể nói được gì với mười hai làn này?
:::
