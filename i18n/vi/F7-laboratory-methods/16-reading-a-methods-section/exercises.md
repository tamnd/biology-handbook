---
title: Bài tập
source: content/F7-laboratory-methods/16-reading-a-methods-section/exercises.md
source_hash: "45b63f4a"
translator: agent:f7-ch16
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số liệu tự đặt thì có ghi rõ.

::: exercise exr:f7-16-read-the-legend {level=1 kind=context}
Một hình cho thấy một cột cao gấp đôi cột kia, với phần chú thích này: "Trung bình của n = 3 mẻ cấy, thanh sai số là độ lệch chuẩn, X chia cho đối chứng nạp mẫu, hiển thị một bản blot tiêu biểu."

1. Hãy nêu một điều mà phần chú thích cho phép bạn suy ra.
2. Hãy nêu hai điều bạn vẫn không nói được từ nó.
3. Bạn sẽ đổi một chữ nào trong phần chú thích để biết thêm nhiều nhất, và đổi thành gì?
:::

::: exercise exr:f7-16-one-in-how-many {level=1 kind=computation}
Bik và cộng sự soát 20 621 bài báo và đánh dấu 782 bài có một trùng lặp không phù hợp [@bik2016].

1. Đó là bao nhiêu phần trăm, đến một chữ số thập phân?
2. Tức là khoảng một trên bao nhiêu bài báo?
3. 782 bài ấy chia thành 230 bản sao đơn giản, 356 bài có phần bị dời hoặc xoay và 196 bài bị sửa đổi. Hãy kiểm rằng chúng cộng lại thành 782, và cho biết mỗi loại chiếm phần nào của 782.
:::

::: exercise exr:f7-16-identifiable-table {level=2 kind=data}
Với mỗi vật liệu trong 238 bài báo, Vasilevsky và cộng sự hỏi liệu người đọc có lấy được đúng vật ấy không. Các số đếm dưới đây lấy từ báo cáo của họ [@vasilevsky2013].

| Vật liệu | Định danh được | Tổng |
| --- | --- | --- |
| kháng thể | 312 | 703 |
| dòng tế bào | 45 | 104 |
| cấu trúc DNA | 64 | 258 |
| thuốc thử knockdown | 175 | 210 |
| sinh vật | 331 | 428 |

1. Hãy cho biết phần định danh được của mỗi vật liệu, làm tròn đến phần trăm.
2. Cộng năm tổng và năm số định danh được, rồi cho biết phần chung của mọi vật liệu.
3. Vật liệu nào nằm thấp nhất so với phần chung? Trong những vật liệu khó gọi tên, cái nào quan trọng nhất khi đọc một bản blot, và vì sao?
:::

::: exercise exr:f7-16-sd-to-se {level=2 kind=computation}
Một phần chú thích cho một trung bình của $n$ mẻ cấy kèm một thanh. Sai số chuẩn là độ lệch chuẩn chia cho căn bậc hai của $n$.

1. Với $n = 3$, sai số chuẩn nhỏ hơn độ lệch chuẩn bao nhiêu lần?
2. Một bản blot có các thanh độ lệch chuẩn dài 0,36. Một người đọc tưởng chúng là thanh sai số chuẩn. Người ấy tin rằng ba mẻ cấy có độ tản bao nhiêu?
3. Bao nhiêu mẻ cấy sẽ làm thanh sai số chuẩn dài bằng một nửa thanh độ lệch chuẩn?
:::

::: exercise exr:f7-16-the-running-ratio {level=2 kind=data}
Ví dụ xuyên suốt của chúng ta có các giá trị tự đặt này của X chia cho Pgk1: ở 25 °C là 1,00, 0,80 và 1,20; ở 37 °C là 2,70, 3,40 và 2,90.

1. Tính trung bình ở mỗi nhiệt độ, và mức tăng theo số lần.
2. Tính độ lệch chuẩn của ba giá trị ở mỗi nhiệt độ.
3. Đổi mỗi độ lệch chuẩn thành một thanh sai số chuẩn, và nói xem một phần chú thích cẩn thận sẽ nêu tên thanh nào.
:::

::: exercise exr:f7-16-flagged-and-true {level=2 kind=derivation}
Một cuộc soát nhìn vào mọi bài báo. Một phần $f$ các bài báo thật sự có một trùng lặp. Cuộc soát gắn cờ một bài có thật với xác suất $c$, và gắn cờ một bài sạch với xác suất $e$.

1. Hãy viết phần của tất cả các bài báo bị gắn cờ.
2. Trong số các bài bị gắn cờ, hãy chỉ ra phần thật sự có một trùng lặp.
3. Lấy $f = 0.038$, $c = 1$ và $e = 0.01$. Phần nào của các bài bị gắn cờ thực ra là sạch? Hãy nói bằng một câu vì sao một tỉ lệ sai nhỏ vẫn đáng kể khi phần có thật là nhỏ.

Các con số được tự đặt cho phép tính này: $f$ mượn tỉ lệ 3,8 phần trăm mà Bik và cộng sự tìm thấy, còn $c$ và $e$ là bịa ra.
:::

::: exercise exr:f7-16-set-up-from-the-paper {level=1 kind=computation}
Errington và cộng sự dự kiến 193 thí nghiệm và thấy dữ liệu họ cần được công khai cho 4 thí nghiệm trong số đó [@errington2021].

1. Phần nào của 193 thí nghiệm có sẵn dữ liệu, làm tròn đến phần trăm?
2. Không một thí nghiệm nào trong 193 dựng lên được chỉ từ bài báo. Phần nào cần một lời từ tác giả?
3. Các tác giả giúp mạnh cho khoảng 41 phần trăm thí nghiệm và không giúp hay không trả lời cho khoảng 32 phần trăm. Phần nằm ở giữa là bao nhiêu?
:::

::: exercise exr:f7-16-name-the-rival {level=1 kind=context}
Với mỗi tuyên bố, hãy nêu một nguyên nhân khác và phép đo duy nhất phân định được hai bên.

1. "Sau khi có thuốc, tế bào sáng hơn, vậy thuốc làm ra nhiều protein X hơn."
2. "Làn được xử lí đậm hơn, vậy cách xử lí làm tăng mọi protein trong đó."
3. "Ba mươi bài báo làm giảm protein với cùng một thuốc thử và sự lớn lên chậm lại, vậy protein ấy cần cho sự lớn lên."
:::

::: exercise exr:f7-16-missing-from-the-abstract {level=2 kind=context}
Một phần tóm tắt tự đặt viết: "Làm giảm biểu hiện protein X khiến tế bào ung thư chậm lại 40 phần trăm (ba thí nghiệm). Tế bào được xử lí bằng một chất ức chế X bán trên thị trường và so với tế bào không xử lí. Hiển thị một ảnh tiêu biểu."

1. Hãy nêu bốn điều người đọc không kiểm được từ đoạn này.
2. Với mỗi điều, hãy cho biết mã định danh, đối chứng hay con số sẽ sửa được nó.
3. Hãy nêu lời giải thích khác mà phần tóm tắt vẫn để đứng vững, và cái làn loại trừ được nó.
:::

::: exercise exr:f7-16-expected-if-independent {level=2 kind=derivation}
Giả sử trong một tạp chí tự đặt, mỗi vật liệu định danh được với xác suất 0,54, theo sự may rủi của riêng nó.

1. Một bài báo nêu ba vật liệu. Xác suất để cả ba đều định danh được là bao nhiêu?
2. Xác suất để ít nhất một vật liệu không định danh được là bao nhiêu?
3. Các bài báo thật làm kém hơn thế với vài vật liệu và tốt hơn với vài vật liệu khác. Hãy nêu một lí do khiến phép đoán độc lập này quá đơn giản.
:::

::: exercise exr:f7-16-time-to-screen {level=2 kind=estimation}
Bik và cộng sự soát 20 621 bài báo bằng mắt [@bik2016]. Giả sử một người đọc đã quen việc mất khoảng một phút cho các ảnh của một bài.

1. Hãy ước lượng số giờ soát cho cả 20 621 bài.
2. Nếu soát 6 giờ mỗi ngày thì mất khoảng bao nhiêu ngày làm việc?
3. Hãy nêu một chi phí của việc soát bằng mắt mà ước lượng này bỏ sót.
:::

::: exercise exr:f7-16-cost-of-a-letter {level=2 kind=estimation}
Một người đọc tự đặt nghiên cứu 20 bài báo cho một bài tổng quan và thấy 7 bài trong số đó bỏ sót một con số mà người ấy cần.

1. Nếu một bức thư tốt mất 30 phút để viết và một nửa số tác giả trả lời, người ấy mong nhận được bao nhiêu thư trả lời, và đã bỏ bao nhiêu giờ vào các bức thư?
2. Người ấy cũng có thể bỏ 7 bài ấy đi. Bài tổng quan mất gì khi làm thế?
3. Trong hai chi phí ấy, cái nào khó đo hơn?
:::

::: exercise exr:f7-16-the-recovery-chain {level=2 kind=computation}
Một phương pháp có ba bước, và mỗi bước giữ lại 90 phần trăm protein. (Bạn đã gặp chuỗi này ở Chương 1.)

1. Phần nào của lượng protein ban đầu đến được bản gel?
2. Một mẫu thứ hai mất 80 phần trăm ở một bước và giữ lại 90 phần trăm ở hai bước kia. Phần nào đến được bản gel, và một tỉ số với đối chứng nạp mẫu che đi hay cho thấy điều này ra sao?
3. Vì sao độ thu hồi của một bước nên có mặt trong danh sách những điều phần phương pháp bỏ sót?
:::

::: exercise exr:f7-16-drug-on-gene-less-cells {level=2 kind=data}
Trong một lần lặp lại tự đặt theo thiết kế của Lin và cộng sự, một loại thuốc được cho là chặn protein X được cho vào các tế bào còn gene và các tế bào đã bị cắt gene. Người ta đo liều làm sự lớn lên giảm một nửa (GI50 của thuốc, tính bằng nmol trên một lít).

| Tế bào | GI50 (nmol/L) |
| --- | --- |
| còn gene, lần 1 | 10 |
| còn gene, lần 2 | 14 |
| cắt gene, lần 1 | 9 |
| cắt gene, lần 2 | 15 |

1. Tính GI50 trung bình cho mỗi loại tế bào.
2. Việc cắt gene có làm đổi liều mà thuốc cần không?
3. Điều này nói gì về tuyên bố rằng thuốc tác động bằng cách chặn protein X?
:::

::: exercise exr:f7-16-write-the-letter {level=3 kind=context}
Hãy tìm một bài báo truy cập mở mà bạn được phép đọc, có một hình với phần chú thích ghi "n = 3" nhưng không nói ba lần ấy có phải là các mẻ cấy riêng rẽ không. Viết một bức thư dưới 150 từ hỏi tác giả đúng một điều bạn cần. Nêu tên hình, xin một hay hai món cụ thể, nói vì sao, và để cho tác giả một lối dễ để nói "tôi không còn giữ cái đó". Đừng nói rằng hình sai.
:::

::: exercise exr:f7-16-figure-in-the-wild {level=3 kind=context}
Hãy tìm một bài báo mở có một bản blot, một biểu đồ cột hay một đồ thị về một protein của nấm men, của một loài cây hay của giun tròn. Lấy một hình. Với mỗi làn hay mỗi nhóm, hãy viết trong đó có gì, nó phải làm gì và nó gỡ mối nghi ngờ nào. Rồi trả lời bằng năm câu: đã đo cái gì, đối chứng nào có ở đó, đối chứng nào còn thiếu, điều gì vẫn chưa bị loại trừ, và bạn sẽ xin các tác giả điều gì.
:::

::: exercise exr:f7-16-program-the-screen {level=3 kind=computation}
Hãy viết một chương trình nhỏ về cuộc soát ảnh của Bik và cộng sự.

1. Từ 20 621 bài báo và tỉ lệ 3,8 phần trăm, hãy gieo số bài có trùng lặp 10 000 lần, mỗi bài bị gắn cờ với xác suất 0,038. Số đếm trung bình là bao nhiêu, và các số đếm tản ra bao xa?
2. Chia mỗi bài bị gắn cờ thành bản sao đơn giản, dời hoặc xoay, hay bị sửa đổi, theo tỉ lệ 230 : 356 : 196. Hãy cho biết trung bình của mỗi loại.
3. Hãy nói bằng hai câu vì sao tỉ lệ của một tạp chí đơn lẻ, từ ít bài báo hơn nhiều, tản ra nhiều hơn tỉ lệ của toàn bộ.
:::
