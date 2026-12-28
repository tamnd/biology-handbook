---
title: Làm cho đúng
source: content/F4-experiments-and-statistics/04-the-unit/05-doing-it-right.md
source_hash: 883d13e6
translator: agent:f4-ch04
reviewed_by: ""
---

Cách chữa giản dị như lỗi. Hãy làm một con số cho mỗi đơn vị trước, rồi so sánh các đơn vị. Đừng đổ các tế bào vào một đống. Với mỗi con chuột, lấy trung bình một trăm tế bào của nó, nên bạn giữ ba con số ở bên được xử lí và ba ở bên giả dược. Rồi chạy phép thử của bạn trên sáu con số ấy, với n là ba mỗi bên. Các lần nhìn đã làm công việc đúng của chúng, làm vững giá trị của mỗi con chuột, và phép đếm dựa trên các con chuột, là nơi thuốc được cho.

@fig:f4-04-summarise cho thấy hai bước. Thứ nhất, bên trong mỗi đơn vị, nhiều lần nhìn sụp xuống một tóm tắt, trung bình. Thứ hai, ngang qua các đơn vị, các tóm tắt được đặt cạnh nhau và so sánh. Độ tản bạn làm việc với giờ là độ tản của các tóm tắt đơn vị, vốn là độ tản của chuột, thứ trung thực. Thanh sai số bạn vẽ được dựng từ ba con số, nên nó rộng, và nó nói sự thật: ba con chuột là một nghiên cứu nhỏ, và bức tranh nên nói vậy.

::: figure fig:f4-04-summarise {fig=f4-04-summarise width=0.85 alt="Một sơ đồ hai bước. Ở bước thứ nhất, mang tiêu đề một con số cho mỗi đơn vị, ba hàng mỗi hàng cho thấy một con chuột bên trái với một chùm chấm tế bào, một mũi tên, và một chấm đơn bên phải mang màu của con chuột ấy. Ba chấm đơn được ghi là trung bình của mỗi con chuột. Ở bước thứ hai, mang tiêu đề so sánh các đơn vị, ba chấm của các con chuột được xử lí đứng thành một cột và ba chấm của các con chuột giả dược đứng thành một cột khác, thấp hơn. Cạnh mỗi cột là trung bình của nó với một thanh sai số rộng. Một dấu ngoặc dưới cả hai cột ghi n bằng ba mỗi bên. Một ghi chú ở đáy ghi độ tản là độ tản của chuột, không phải của tế bào."}
Cách chữa trong hai bước. Thứ nhất sụp nhiều lần nhìn vào mỗi con chuột thành một con số, trung bình của nó. Rồi so sánh các con số ấy ngang qua các con chuột. Phép đếm là số con chuột, và thanh sai số, dựng từ ba con số, rộng một cách trung thực.
:::

Cách chữa hai bước này là cái giản dị nhất trong một họ các câu trả lời đúng, và nó là cái cần với trước. Khi thiết kế có nhiều tầng hơn, chuột bên trong lồng bên trong phòng, hoặc số lần nhìn mỗi đơn vị khác nhau nhiều, thì một mô hình giữ các tầng tách ra làm cùng công việc với nhiều chăm hơn, bằng cách ước lượng độ tản ở mỗi tầng trên quyền riêng của nó. Bạn sẽ gặp các mô hình như vậy ở Chương 13 và lần nữa ở tập sau về các mô hình với nhiều tầng. Với một tổ phẳng gồm các lần nhìn bên trong các đơn vị, trung bình mỗi đơn vị cho cùng câu trả lời trung thực, và nó không cần máy móc.

::: example ex:f4-04-worked (Ba con chuột làm đúng)
Các con chuột được xử lí cho trung bình tế bào 42, 51 và 39 đơn vị; các con chuột giả dược cho 30, 28 và 35. Giờ bạn có ba con số mỗi bên. Trung bình được xử lí là 44, trung bình giả dược 31, một khác biệt là 13. Độ tản bên trong mỗi bên, ngang qua ba con chuột, là cái một phép thử cân khác biệt với, và với ba mỗi bên phép thử trung thực về việc điều ấy không chắc đến đâu. Nếu thay vào đó bạn gộp sáu trăm tế bào, khác biệt 13 sẽ đến gói trong một độ tản dựng trên ba trăm, chặt quá, và một giá trị p hứa nhiều hơn ba con chuột có thể hứa.
:::

Vài thói quen giữ đơn vị thẳng từ đầu. Hãy gọi tên đơn vị trong kế hoạch, trước mọi dữ liệu, và viết bên cạnh nó số đơn vị bạn sẽ chạy. Ghi lại mỗi phép đo đến từ đơn vị nào, để các lần nhìn luôn có thể lần ngược về và sụp lại. Báo cáo số đơn vị, không phải số lần nhìn, làm n của nghiên cứu, và nói bao nhiêu lần nhìn đã vào mỗi tóm tắt đơn vị. Nếu một người duyệt không thể phân biệt đơn vị với lần nhìn của bạn trong hình, hãy vẽ lại cho tới khi họ phân biệt được.

Cái lợi từ sự chăm này không phải một kết quả chặt hơn. Nó là một kết quả thật. Nghiên cứu trung thực về ba con chuột có thể để bạn không chắc, và đó là cảm giác đúng để rời đi, vì ba con chuột không nhiều. Cách chữa không làm thuốc có tác dụng. Nó làm sự chắc chắn của bạn khớp với chứng cứ của bạn, vốn là mục đích cả tập sách. Khi bạn cần thêm sự chắc chắn, câu trả lời là thêm đơn vị, thêm chuột, không phải thêm lần nhìn vào những con chuột bạn đã có. Thêm bao nhiêu là chủ đề của Chương 15 [[statistical-power>]].

::: check chk:f4-04-do-it
Một người làm việc đo 10 lá trên mỗi cây trong 6 cây, 3 được cho ăn và 3 không, 60 lá cả thảy. Hãy viết hai bước phân tích cái này theo cách đúng, và nói n cho phép so sánh cuối là gì.
:::

::: check chk:f4-04-more-confidence
Nghiên cứu ba con chuột của bạn ra không chắc. Một đồng nghiệp đề nghị đo 200 tế bào mỗi con chuột thay cho 100 để làm nó chắc hơn. Điều ấy có giúp không? Bạn nên làm gì thay vào đó?
:::
