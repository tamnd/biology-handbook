---
title: Vượt ngoài dữ liệu
source: content/F4-experiments-and-statistics/14-lines/05-beyond-the-data.md
source_hash: 8fbf3f31
translator: agent:f4-ch14
reviewed_by: ""
---

Một đường đã khớp được vẽ qua hết bề rộng của một đồ thị, và nó không dừng ở điểm cuối. Bút chì chạy tiếp quá rìa, và sự cám dỗ đọc nó ở đó cũng vậy. Đường thẳng của con dế, $\hat{y} = -2 + 2 x$, được khớp với các buổi tối từ 14 đến 22 độ. Không có gì trong năm điểm nói thay cho 2 độ hay 40 độ. Vậy mà đường thẳng cho một câu trả lời ở bất kì nhiệt độ nào bạn đưa vào, và câu trả lời trông vững như những câu trả lời trong phạm vi. Nó không vững như thế.

Đẩy đường thẳng về đầu lạnh và nó hỏng ngay. Ở 0 độ nó dự đoán $\hat{y} = -2 + 2 \times 0 = -2$ tiếng gáy, một số đếm dưới không, điều không con dế nào làm được. Trước 0 độ khá xa con dế đã ngừng gáy, nên mối quan hệ thật uốn xuống tới không rồi nằm ngang, trong khi đường thẳng chạy tiếp vào các số âm. Đẩy đường thẳng về đầu nóng và nó hỏng theo cách kia: nó dự đoán ngày càng nhiều tiếng gáy, nhưng trên một nhiệt độ nào đó con dế chậm lại, rồi chết, và nhịp gáy giảm. Đường thẳng là một bức tranh đúng của dữ liệu giữa 14 và 22 độ và là một bức tranh sai ở bên ngoài.

::: definition def:f4-14-extrapolation (Ngoại suy)
**Ngoại suy** là việc đọc một đường đã khớp ngoài phạm vi của dữ liệu mà nó được khớp. Đường thẳng chỉ được biết là đúng ở nơi có các điểm. Vượt quá giá trị nhỏ nhất và giá trị lớn nhất của phép đo thứ nhất, dạng đường thẳng là một phỏng đoán, và một mối quan hệ sinh học trông thẳng trên một phạm vi ngắn thường uốn cong trên một phạm vi dài hơn.
:::

Lí do phỏng đoán đó không an toàn là một đường thẳng gần như không bao giờ là hình dạng thật của một mối quan hệ sinh học trên một phạm vi rộng. Tăng trưởng chậm lại khi một cơ thể gần tới cỡ đầy đủ. Một tốc độ tăng theo nhiệt độ, rồi giảm khi hơi nóng làm hại con vật. Một liều thuốc có ích đến một mức, rồi không làm gì thêm, rồi gây hại. Trên một phạm vi hẹp mỗi thứ này trông thẳng, và một đường thẳng khớp tốt, đó là lí do đường thẳng dùng được bên trong dữ liệu. Kéo cùng đường thẳng đó qua một phạm vi rộng và nó tiếp tục tăng khi mối quan hệ thật đã quay đầu, nên bạn đọc càng xa ra ngoài thì dự đoán càng lệch xa sự thật.

::: example ex:f4-14-read-out (Đọc đường thẳng quá xa)
Đường thẳng của con dế khớp với các buổi tối từ 14 đến 22 độ, nơi nó dự đoán các nhịp gáy từ $\hat{y} = -2 + 2 \times 14 = 26$ đến $\hat{y} = -2 + 2 \times 22 = 42$, gần với các số đếm. Đọc nó ở 35 độ và nó dự đoán $\hat{y} = -2 + 2 \times 35 = 68$ tiếng gáy trong 15 giây. Không ai đo con dế ở gần 35 độ, và không có gì trong năm cặp nói rằng sự đi lên kéo dài đến đó. Vậy số 68 đến từ công thức chứ không phải từ dữ liệu. Báo cáo trung thực cho biết phạm vi mà đường thẳng được khớp và chỉ đọc đường thẳng bên trong phạm vi đó.
:::

@fig:f4-14-extrapolation vẽ đường thẳng liền nét qua năm điểm và đứt nét ở ngoài chúng, với phần đứt nét chạy xuống dưới không ở đầu lạnh và leo xa quá mọi số đếm trong dữ liệu ở đầu nóng. Phần liền nét là kết quả; phần đứt nét là lời cảnh báo. Quy tắc giản dị là đánh dấu phạm vi của dữ liệu và chỉ đọc đường thẳng giữa giá trị nhỏ nhất và giá trị lớn nhất bạn đã đo.

::: figure fig:f4-14-extrapolation {fig=f4-14-extrapolation width=0.9 alt="Một biểu đồ phân tán của tiếng gáy theo nhiệt độ trên một phạm vi rộng, từ không đến ba mươi sáu độ. Năm điểm đo được nằm giữa mười bốn và hai mươi hai độ, và đường đã khớp được vẽ liền nét qua đoạn đó. Ngoài các điểm đường thẳng đứt nét: về phía lạnh nó xuống dưới không tiếng gáy ở gần không độ, một số đếm không con dế nào làm được; về phía nóng nó leo đến khoảng bảy mươi tiếng gáy, xa quá mọi số đếm trong dữ liệu. Một đường ngang mờ đánh dấu không tiếng gáy, và dải của phạm vi đo được tô bóng. Phần liền nét khớp với dữ liệu và phần đứt nét là lời cảnh báo."}
Cùng đường thẳng đó, liền nét trên phạm vi dữ liệu được tô bóng và đứt nét ở ngoài. Ở 0 độ phần đứt nét nằm dưới không tiếng gáy, và ở 35 độ nó nằm ở 68. Không con số nào trong hai số đó được đo, và số đầu thì không thể có.
:::

::: check chk:f4-14-extrapolate
Một đường thẳng khớp với chiều cao của trẻ từ 5 đến 10 tuổi cho độ dốc khoảng 6 xentimét cho mỗi năm. Một người đọc dùng nó để dự đoán chiều cao ở tuổi 40. Hãy nói cách dùng đó sai ở đâu, và đường cong thật của chiều cao theo tuổi làm gì sau tuổi thiếu niên mà đường thẳng không làm.
:::

Hai lời cảnh báo này, lời của mục trước và lời của mục này, có chung một gốc. Một đường thẳng là một tóm tắt, và một tóm tắt chỉ an toàn cho dữ liệu mà nó tóm tắt và cho câu hỏi mà nó được dựng để trả lời. Hãy đọc bên trong phạm vi, và khẳng định sự đi cùng nhau chứ không phải nguyên nhân, thì đường thẳng của chương này là một công cụ vững. Đọc quá rìa, hay đọc một nguyên nhân vào nó, thì cùng đường thẳng đó đánh lạc hướng. Báo cáo trung thực của Chương 16 sẽ đòi bạn nói rõ cả hai điều: phạm vi bạn đã khớp, và bạn đang khẳng định một mối liên hệ hay một nguyên nhân.
