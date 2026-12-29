---
title: Một nửa số mô hình không chạy
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/01-half-of-the-models-would-not-run.md
source_hash: "24ec638b"
translator: agent:f5-ch16
reviewed_by: ""
---

Một tế bào nấm men nảy chồi, một tế bào tim đập, một hormone tăng lên trong máu sau bữa ăn. Có người đã đo từng thứ ấy, viết ra các tốc độ thay đổi cho nó và công bố đường cong. Những người trông coi BioModels, một bộ sưu tập công cộng các mô hình như thế, sống bằng nghề đọc các bài báo này. Việc của họ là gõ từng mô hình vào máy, rồi xem bức tranh của bài báo có hiện ra không.

Năm 2021 họ đếm xem điều đó xảy ra thường xuyên đến đâu [@tiwari2021]. Bài báo của họ viết về 455 mô hình, tất cả đều làm bằng các tốc độ thay đổi, từ mô hình nhỏ nhất có 3 đại lượng đến mô hình lớn nhất có 200.

::: evidence ev:f5-16-455-models (Bao nhiêu mô hình đã công bố cho lại bức tranh của chính mình?)
*Câu hỏi.* Hãy lấy một mô hình đã công bố về một vật sống. Khi người khác chạy nó, nó có cho lại hình của bài báo không?

*Phương pháp.* Krishna Tiwari và cộng sự lấy 455 mô hình. Với 389 mô hình, họ tự tay gõ các phương trình và các con số từ bài báo. Với 66 mô hình còn lại, các tác giả đã gửi tệp. Rồi họ chạy từng mô hình và so kết quả với bài báo. Chỉ cần một hình ra đúng là được tính là thành công [@tiwari2021].

*Quan sát.* Ở đây không thể có nhóm đối chứng. Nhưng 66 tệp của các tác giả là một chỗ so sánh có ích, vì trong đó không có người lạ nào gõ nhầm được. Trong số này, 37 tệp cho ra hình ngay, còn 29 thì không.

*Kết quả.* Trong cả 455 mô hình, 233 mô hình cho ra hình ngay. 40 mô hình nữa cho ra hình sau khi nhóm sửa một lỗi nhỏ trong bài báo, và 13 mô hình nữa nhờ các tác giả giúp. 169 mô hình cuối thì không.

*Loại trừ.* Không đúng là một mô hình đã in thì thường chạy được. Lỗi gõ của nhóm cũng không giải thích được các thất bại, vì 29 trong 66 tệp do chính tác giả làm ra cũng thất bại.

*Còn bỏ ngỏ.* Nhóm cũng có thể đã nhầm, và họ nói rõ điều đó. Các mô hình là những mô hình đến với một bộ sưu tập, nên các ngành khác có thể tốt hơn hay kém hơn. Với 70 trong 169 mô hình, không ai biết lí do.
:::

Hãy tự tính các phần: 233 trên 455 là 51 phần trăm, và 169 trên 455 là 37 phần trăm. Vậy một nửa số mô hình chạy đúng như đã in, và hơn một phần ba thì không bao giờ chạy. Trung bình nhóm mất khoảng một tuần cho mỗi mô hình.

## Đã thiếu những gì

Có thể bạn chờ đợi toán sai. Phần lớn là chuyện tẻ nhạt hơn. Với 99 trong 169 mô hình, nhóm nêu được lí do. Trong 52 bài báo, một tham số không có giá trị, và trong 44 bài thì thiếu các giá trị ban đầu. Trong 36 bài, các phương trình không ăn khớp với nhau, chẳng hạn vì có một đại lượng được dùng mà không phương trình nào mô tả. 70 mô hình còn lại vẫn là câu đố: bài báo trông đầy đủ, còn bức tranh thì không hiện ra.

40 mô hình sửa được cho thấy một lỗi có thể nhỏ đến đâu. Một dấu cộng đứng ở chỗ của dấu trừ. Một số hạng rơi mất khi in. Một dấu thập phân bị dời, nên 0,001 đã thành 0,01. Một nồng độ được ghi bằng micromol trên lít trong khi ý là nanomol trên lít. Mỗi lỗi như thế là một dấu trên một trang.

Bạn có hỏi các tác giả được không? Nhóm đã hỏi, cho 90 mô hình. 27 lần có câu trả lời, và sau đó 13 mô hình trong số này chạy được.

::: example ex:f5-16-ask-the-authors (Một lá thư đáng giá bao nhiêu?)
Trong 90 lá thư, 27 lá được trả lời, nên khả năng có câu trả lời là $27/90 = 0.30$. Trong 90 lá thư, 13 lá dẫn đến một mô hình chạy được, nên một lá thư sửa được mô hình với khả năng khoảng $13/90 = 0.14$. Tức là một trên bảy. Mười tác giả thì ba người trả lời, dù bài báo là công trình của chính họ. Bài báo thì ở lại, nên điều người lạ cần phải nằm trong bài báo hoặc ngay bên cạnh nó.
:::

## Chạy lại được không có nghĩa là đúng

233 mô hình ấy cho thấy gì? Rằng các phương trình, các con số và bức tranh của chúng thuộc về nhau. *Chạy lại* một mô hình là chạy cùng các quy tắc với cùng các con số và có được cùng bức tranh. Đó là điều nhỏ nhất bạn có thể đòi hỏi. Nó không nói rằng tế bào cư xử như thế, hay một phòng thí nghiệm khác sẽ đo được điều ấy.

Vậy đừng coi các chấm đặc là 233 mô hình đúng. Và đừng coi các dấu chéo là 169 mô hình sai. Dấu chéo nghĩa là bạn không tìm ra được. Tập F4 có câu hỏi rộng hơn về [[reproducibility>|khả năng tái lập]]: điều gì hiện ra khi người ta làm lại cả một nghiên cứu.

::: check chk:f5-16-a-wrong-model-that-repeats
Một mô hình về cơn sốt nói rằng cơ thể cứ lạnh dần mãi mãi. Bạn chạy nó với các con số của bài báo và có được đường cong của bài báo, đến chữ số cuối cùng. Mô hình đã được chạy lại chưa? Nó có đúng không?
:::

::: check chk:f5-16-count-the-overlap
Một người bạn cộng $52 + 44 + 36 = 132$ rồi bảo chắc phải có chỗ nhầm, vì nhóm chỉ nêu lí do cho 99 mô hình. Bạn trả lời thế nào?
:::

Có phải hết hi vọng khi một bài báo không có tệp, không có chương trình và không còn tác giả nào sống? Hãy thử với một bài đã hơn một trăm tuổi.
