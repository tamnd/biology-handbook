---
title: Hình vẽ của dữ liệu
source: content/F6-programming-for-biologists/10-pictures-of-data/index.md
source_hash: "586acb52"
translator: agent:f6-ch10
reviewed_by: ""
---

::: figure fig:f6-10-opening-plate {fig=f6-10-opening-plate width=1 alt="Một con chim cánh cụt nhìn nghiêng, có một cây thước dọc theo một cánh chèo và một chiếc cân lò xo bên cạnh. Hai tấm thẻ ghi 181 mm và 3 750 g. Một mũi tên dẫn tới một tờ giấy có hai trục, chiều dài cánh chèo sang phải và khối lượng cơ thể lên trên. Một hình tròn lớn màu lam nằm ở 181 mm và 3 750 g, nối với cả hai trục bằng đường đứt nét, giữa 341 chấm nhỏ màu nhạt."}
Một con chim, hai con số, một điểm. Con chim cánh cụt đầu tiên của bảng có cánh chèo dài 181 mm và khối lượng 3 750 g [@gorman2014]. Mỗi chấm nhạt là một con chim khác, được đo theo cùng một cách.
:::

Trên một hòn đảo gần bờ biển Nam Cực, một con chim cánh cụt đang ấp trứng. Người ta nhấc nó ra thật cẩn thận. Họ đặt thước dọc theo cánh chèo bên phải, rồi treo con chim trong một chiếc túi vào cân lò xo. Họ ghi lại hai con số, đặt con chim về tổ và đi tiếp tới con sau. Họ làm như thế suốt ba mùa hè liền [@gorman2014].

Bạn đã biết cái bảng sinh ra từ công việc ấy ở Chương 7, Tệp và bảng. Nó có 342 con chim đủ cả hai con số. Không ai nhìn một cái bảng như vậy mà thấy được chim có cánh chèo dài có phải là chim nặng hay không.

Bây giờ hãy cho mỗi con chim một chỗ trên tờ giấy: cánh chèo càng dài thì càng ở bên phải, và chim càng nặng thì càng ở trên cao. Đó là @fig:f6-10-opening-plate. Mọi con số vẫn còn đó, và mắt bạn thu nhận tất cả trong một lần nhìn.

Trong chương này, bạn viết chương trình vẽ bức hình ấy. Bạn không cần công cụ mới nào, vì một bức hình có thể là một văn bản mà bạn viết từng dòng. Ở cuối chương, bạn đi ngược con đường, và lấy các con số ra từ một tấm ảnh chụp sáu chiếc cốc. Một con số tìm được chỗ của nó trong bức hình như thế nào, và một bức hình đánh lừa ta ra sao?

## Mục tiêu

Sau chương này bạn có thể:

- đổi một giá trị đo được thành một chỗ trên giấy, bằng tay và bằng một hàm;
- viết một bức hình thành tệp SVG từ một chương trình Go, có dấu, trục, vạch chia và đơn vị;
- vẽ mọi điểm của một bộ dữ liệu, và nhận ra những điểm che khuất điểm khác;
- chọn hình dạng và màu sắc mà người đọc nào cũng dùng được;
- tìm ra chỗ sai trong một hình vẽ của dữ liệu, và sửa nó;
- đọc màu sắc của một tấm ảnh như những con số, và đo độ đậm của phẩm màu bằng chúng.

## Bạn đã sẵn sàng chưa?

Đáp án ở phần đầu của lời giải.

::: check chk:f6-10-ready
1. *Struct* `penguin` có những phần nào, và `birds[0].mass` cho gì? (Chương 5, Nhiều thứ cùng lúc.)
2. Một chương trình ghi một tệp bằng `os.Create`. Vì sao ở cuối ta hỏi `file.Close()` xem có lỗi không? (Chương 7, Tệp và bảng.)
3. `readPenguins` trả về những gì, và vì sao hai trong số 344 hàng bị bỏ ra? (Chương 7, Tệp và bảng.)
4. Một đường thẳng được khớp qua các điểm. Độ dốc của nó cho biết điều gì? (Tập F4, Chương 14.)
:::

## Bản đồ của chương

@fig:f6-10-chapter-map cho thấy bảy trạm. Trạm cuối đi từ một bức hình trở về các con số.

::: figure fig:f6-10-chapter-map {fig=f6-10-chapter-map width=1 alt="Một con đường với bảy trạm có đánh số. Một, một cây thước với một chấm giữa hai đầu. Hai, một chiếc đĩa với ba khuẩn lạc màu nâu, cái lớn nhất ở phía dưới bên phải. Ba, một cây đậu bên cạnh một trục. Bốn, một đám chấm. Năm, một hình tròn, một hình vuông và một hình tam giác. Sáu, một cột ngắn và một cột dài. Bảy, một chiếc lá nằm trên một lưới ô."}
Bảy trạm. Một giá trị tìm được chỗ của nó ở @sec:from-number-to-place-on-paper, và từ ngữ tạo ra dấu ở @sec:a-picture-made-of-words. Các trục đến ở @sec:axes-by-program, và mọi con chim cánh cụt ở @sec:all-points-of-the-penguins. @sec:colours-for-every-reader và @sec:the-same-data-badly-and-well nói về một bức hình trung thực, còn @sec:a-photograph-is-a-grid-of-numbers có bài thực hành.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Bạn vẽ chiều cao của một cây đậu trong bốn ngày, và chương trình đặt mỗi điểm đúng số bước dọc theo trục. Bạn mở bức hình ra. Nó vẫn có thể sai ở đâu?
2. Bạn cho phẩm màu xanh lam vào nước, rồi cho lượng phẩm gấp đôi vào cùng một lượng nước. Bạn chụp ảnh cả hai cốc. Giá trị đỏ của bức ảnh có giảm còn một nửa không?

@sec:axes-by-program trả lời câu thứ nhất. @sec:a-photograph-is-a-grid-of-numbers trả lời câu thứ hai.
