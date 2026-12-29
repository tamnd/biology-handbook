---
title: Quả trứng không quay lại được
source: content/F5-mathematical-models-in-biology/07-switches/06-an-egg-that-cannot-go-back.md
source_hash: "84a16ccf"
translator: agent:f5-ch07
reviewed_by: ""
---

Trong buồng trứng của ếch có vuốt châu Phi, *Xenopus laevis*, có những tế bào rộng một milimét. Đó là những trứng chưa chín. Chúng đã dừng lại trước lần phân chia kế tiếp, và chờ. Rồi một hormone đến, trong phòng thí nghiệm là progesterone, và trong vài giờ trứng chín. Một đốm nhạt hiện ra trên nửa sẫm. Trứng đã chín thì không quay lại khi hormone bị rửa đi [@ferrell2012]. Đáp ứng của một quả trứng như thế là trọn vẹn hay một phần, và điều gì giữ nó?

## Cả nhóm trông mềm

Dấu vết của sự chín trong trứng là một protein tên là MAPK, được bật khi các nhóm phosphate gắn vào nó. Hãy lấy nhiều nhóm trứng, cho mỗi nhóm một nồng độ hormone khác nhau, nghiền cả nhóm với nhau rồi đo xem bao nhiêu MAPK đang bật. Kết quả là một đường cong mềm. Càng nhiều hormone thì số đọc càng nhích lên từng chút, như một đường cong Hill có số mũ khoảng 1. Không có gì ở đó trông giống một công tắc.

Đây chính là cái bẫy của chiếc bình. James Ferrell và Eric Machleder không nghiền trứng theo nhóm. Họ đo từng quả một.

::: evidence ev:f5-07-single-eggs (Một quả trứng có bật một nửa không?)
*Câu hỏi.* Cả nhóm đáp ứng mềm. Một quả trứng có đáp ứng mềm như vậy không?

*Phương pháp.* Từng quả trứng nhận một trong nhiều nồng độ progesterone. Sau đó phần MAPK đang bật được đo ở mỗi quả [@ferrell1998].

*Đối chứng.* 19 quả trứng không nhận hormone. Một phép thử thêm: một số trứng bị ngăn không cho tạo protein mới. Ở chúng, vòng mô tả bên dưới bị cắt.

*Kết quả.* Mỗi quả trong 209 quả trứng có hơn 90 phần trăm hoặc chưa tới 10 phần trăm lượng đầy đủ. Không quả nào ở giữa. Với nhiều hormone hơn thì có nhiều trứng bật hơn, chứ không quả nào bật nhiều hơn. Khi việc tạo protein bị chặn, nhiều trứng đứng ở giữa.

*Loại trừ.* Một đáp ứng mềm trong từng quả trứng. Đường cong mềm của cả nhóm là số đếm những trứng đã nhảy.

*Còn bỏ ngỏ.* Phép thử cho thấy một đáp ứng dứt khoát. Nó chưa cho thấy trạng thái ấy giữ được khi không có tín hiệu, vì hormone vẫn còn đó.
:::

Làm sao những quả trứng dứt khoát tạo thành một nhóm mềm? Chúng chỉ cần khác nhau một chút. Đây là mười quả trứng với ngưỡng tự đặt.

| Hormone, đơn vị tự đặt | 1 | 2 | 3 | 5 | 8 | 13 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Số trứng bật lên ở nồng độ này | 1 | 1 | 2 | 2 | 2 | 1 | 1 |
| Số trứng đang bật, trên 10 | 1 | 2 | 4 | 6 | 8 | 9 | 10 |

Hàng dưới cùng leo lên mà không có bước nhảy lớn, vậy mà chưa quả trứng nào từng bật một nửa. @fig:f5-07-frog-eggs đặt mười quả trứng bên cạnh số đọc của cả nhóm.

::: figure fig:f5-07-frog-eggs {fig=f5-07-frog-eggs width=1 alt="Phần a, cả nhóm: bảy chấm cho tỉ lệ trứng đang bật, tăng từng bước từ 10 đến 100 phần trăm khi hormone đi từ 1 đến 20. Phần b, từng quả trong mười quả trứng: mười hàng vòng tròn, mỗi cột ứng với một nồng độ hormone. Trong mỗi hàng, các vòng tròn để trống cho tới ngưỡng của quả trứng và tô đầy từ đó trở đi."}
Những quả trứng dứt khoát và một nhóm mềm, với số tự đặt. (a) Số đọc của cả nhóm. (b) Mười quả trứng đằng sau nó, mỗi quả một hàng. Thang hormone là thang lôgarit.
:::

## Vòng trong quả trứng

Chuỗi ấy như sau. Hormone cho phép trứng tạo ra một protein tên là Mos. Mos, qua một protein nữa, bật MAPK. Còn MAPK đang bật thì làm trứng giữ lại và tạo ra thêm Mos. Mọi mũi tên đều mang dấu cộng. Vậy đây là một vòng dương tính không có dấu trừ nào trên đường. Chỗ cong cũng có, vì trong chuỗi có nhiều bước mà mỗi bước cần hơn một nhóm phosphate [@ferrell1998].

Một vòng có chỗ cong có thể có hai trạng thái. Nó có giữ được chúng khi không có tín hiệu hay không thì tuỳ độ mạnh của nó, như bạn đã thấy ở @fig:f5-07-weak-strong. Năm 2003, Wen Xiong và James Ferrell thử điều này. Những quả trứng nhận tín hiệu trong thời gian ngắn thì đáp ứng vĩnh viễn. Khi vòng bị chặn, tín hiệu ngắn cho đáp ứng ngắn [@xiong2003]. Vậy trí nhớ cần có vòng, và nó không chỉ là một sự tàn đi chậm.

| | Các gene đường sữa, vòng yếu | Trứng đang chín, vòng mạnh |
| --- | --- | --- |
| Chuyển trạng thái khi | tín hiệu vượt một ngưỡng | tín hiệu vượt một ngưỡng |
| Khi tín hiệu giảm một chút | vẫn bật | vẫn bật |
| Khi tín hiệu mất | tắt sau một thời gian | vẫn bật |
| Trong mô hình | $q$ dưới 2 | $q$ trên 2 |

Hãy đọc hàng cuối một cách cẩn thận. Phương trình của chương này có một ô, còn quả trứng có nhiều. Chỉ có *hình dạng* là giống nhau. Mô hình của Ferrell cho nó có chỗ cong gắt hơn, với số mũ 5 ở chỗ của 2 [@ferrell2012].

::: example ex:f5-07-which-picture (Cách đọc một công tắc mới từ ba phép đo)
Một tế bào thuộc loại chưa biết thì tắt khi không có tín hiệu và bật khi có tín hiệu mạnh. Bạn muốn biết bức tranh nào hợp với nó. Hãy đi xuống theo cây câu hỏi này.

*Câu hỏi thứ nhất: có tế bào riêng lẻ nào đứng ở giữa không?* Nếu có, ở nhiều cường độ, nó đi theo tín hiệu, và bạn dừng được rồi. Nếu không, đi tiếp.

*Câu hỏi thứ hai: ở một tín hiệu vừa phải, các tế bào đến từ "tắt" và các tế bào đến từ "bật" có khác nhau không, và chúng có còn khác nhau sau khi chờ lâu hơn không?* Nếu không, đáp ứng dứt khoát nhưng không có trí nhớ. Nếu có, đi tiếp.

*Câu hỏi thứ ba: lấy tín hiệu đi và chờ nhiều lần $1/g$. Tế bào có còn bật không?* Nếu không, vòng yếu. Nếu có, vòng mạnh, hoặc sự mất đi chậm tới mức bạn chưa chờ đủ lâu.

Các gene đường sữa cho: không, có, không. Quả trứng cho: không, có, có.
:::

## Vì sao điều này đáng quan tâm ngoài ao ếch

Cơ thể bạn có vài trăm loại tế bào, và gần như tất cả có cùng bộ gene. Một tế bào da phân chia thì cho ra tế bào da. Nhiều trạng thái như thế bắt đầu bằng một tín hiệu đã mất từ lâu. Các nhà sinh học gọi con đường dẫn tới chúng là [[cell-differentiation>|biệt hoá tế bào]]. Những vòng trong đó protein hỗ trợ việc tạo ra chính mình là một cách giữ trạng thái như vậy. Các dấu trên DNA và trên phần đóng gói của nó, tức [[epigenetic-mark>|dấu biểu sinh]], là một cách khác, và chúng được chép lại khi tế bào phân chia. Ở phần lớn các loại tế bào, chưa rõ mỗi cách góp bao nhiêu. Mô hình cho bạn biết phải làm gì: cắt vòng, chờ, và xem tế bào có quên không.

::: check chk:f5-07-soft-group
Trong bảng mười quả trứng, mỗi quả có toàn bộ MAPK đang bật hoặc không có gì. Một nhóm bị nghiền chung sẽ cho tỉ lệ nào ở nồng độ 5? Hàng ấy sẽ trông thế nào với mười quả trứng có ngưỡng bằng nhau?
:::

::: check chk:f5-07-long-enough
Một protein mất đi với $g = 0.02$ mỗi giờ. Một tế bào vẫn bật 10 giờ sau khi tín hiệu mất. Đó có phải là bằng chứng của một vòng mạnh không?
:::
