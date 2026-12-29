---
title: Mô hình dùng để làm gì
source: content/F5-mathematical-models-in-biology/01-what-a-model-is-for/index.md
source_hash: "cec20b38"
translator: agent:f5-ch01
reviewed_by: ""
---

::: figure fig:f5-01-opening-plate {fig=f5-01-opening-plate width=1 alt="Một trận cảm bịa ra trên con tàu có 100 người. Khung a, mười nhân mười chấm cho ngày 4: 73 chấm rỗng là chưa mắc, 14 chấm đặc là đang bệnh, 13 chấm gạch chéo là đã khỏi. Khung b, một bảng gồm ngày, chưa mắc, đang bệnh, đã khỏi: 0, 95, 5, 0; 1, 91, 7, 2; 2, 86, 9, 5; 3, 80, 12, 8; 4, 73, 14, 13. Khung c, ba ô S, I và R xếp hàng với mũi tên liền từ S sang I và từ I sang R. Khung d, ba phương trình cho tốc độ thay đổi của chúng."}
Một trận dịch, vẽ bốn lần: (a) bằng chấm, vào ngày 4, (b) bằng bảng, (c) bằng ô và mũi tên, (d) bằng phương trình. Con tàu, bệnh cảm và mọi con số đều là bịa ra.
:::

Một con tàu đang ở giữa biển với 100 người. Không ai lên tàu và không ai rời tàu. Sáng đầu tiên, năm người bị cảm. Một tuần sau, các hành lang đầy tiếng ho, và ba tuần sau thì mọi chuyện qua đi. Vậy mà 16 người không hề mắc.

Không ai trốn trong phòng, và bệnh cảm cũng không yếu đi. Vậy vì sao nó dừng lại trước khi đến được mọi người?

Bạn có thể xem xét từng người trong 100 người mà không tìm ra câu trả lời. Câu trả lời nằm ở cách số người bệnh và số người khoẻ tác động lên nhau từ ngày này sang ngày khác. @fig:f5-01-opening-plate cho thấy những con số ấy theo bốn cách. Các chấm gần với con người nhất. Bảng thì đếm họ. Các ô nói ai có thể thành ai, và ba dòng ngắn ở (d) nói nhanh chừng nào. Mỗi bức tranh bỏ đi một thứ: gương mặt, căn phòng, cái tên, và cuối cùng là cả các ngày. Thế nhưng bức cuối cùng, nghèo nhất trong bốn bức, lại là bức trả lời được câu hỏi. Đến cuối chương, bạn sẽ đọc nó như đọc một câu văn, và bạn sẽ tự vẽ được một bức của mình.

Năm 1927, William Kermack và Anderson McKendrick, làm việc ở Edinburgh, hỏi chính câu hỏi ấy về những trận dịch có thật [@kermack1927]. Có phải một trận dịch chỉ kết thúc khi không còn ai để lây? Không kính hiển vi nào nói được cho họ biết. Ba năm trước đó, một vụ nổ trong phòng thí nghiệm đã lấy đi đôi mắt của Kermack [@mactutorkermack]. Hai người viết ra những gì họ giả định, đổi chúng thành phương trình, rồi đi theo các phương trình đến cùng. Chương 10, Dịch bệnh, kể trọn câu chuyện.

Thứ họ có không phải là bản sao đúng của một trận dịch. Trong các phương trình của họ, không ai có tên, có phòng hay có một ngày tồi tệ. Nói thẳng ra, họ cố ý dùng một bức tranh sai. **Một tấm bản đồ sai có ích không?** Chương này trả lời là có, và nó nói khi nào, cho việc gì, và làm sao bạn nhận ra mình đã dùng nó cho quá nhiều việc.

## Mục tiêu

Sau chương này bạn có thể:

- nói một mô hình giữ gì, bỏ gì, và với câu hỏi nào thì như thế là đúng;
- biến một câu chuyện ngắn thành ô và mũi tên;
- chạy một mô hình bằng tay, và phân biệt biến trạng thái với tham số;
- viết ra các giả định của một mô hình, và tìm giả định mà một sự kiện cho trước làm gãy;
- nói một mô hình đang mô tả, dự đoán hay giải thích;
- tự dựng ba mô hình cho một câu chuyện nhỏ.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi.

::: check chk:f5-01-ready
1. Một chiếc ô tô đi 60 kilômét trong một giờ. Đơn vị của tốc độ là gì, và đơn vị của tốc độ nhân với thời gian là gì? (Tập F1, Những chữ số trung thực.)
2. Mười tế bào nhân đôi ba lần. Có bao nhiêu tế bào? (Tập F1, Tăng trưởng.)
3. Nói bằng lời, $\mathrm{d}N/\mathrm{d}t$ cho biết gì, khi $N$ đếm số cá và $t$ là thời gian tính bằng ngày? (Toán 3.0, Tập N1.)
4. Bạn ước tính số lá của một cái cây bằng số cành con nhân với số lá trên một cành con. Bạn phải biết con số nào kĩ hơn? (Tập F1, Mặt sau phong bì.)
:::

## Bản đồ của chương

@fig:f5-01-chapter-map cho thấy đường đi.

::: figure fig:f5-01-chapter-map {fig=f5-01-chapter-map width=1 alt="Một con đường với tám chặng trên hai hàng, mỗi chặng có một hình vẽ nhỏ. Dưới tiêu đề từ câu chuyện đến quy tắc: 1, một bản đồ sai; 2, ô và mũi tên; 3, bốn ngày tính tay; 4, các giả định. Dưới tiêu đề mô hình làm được gì: 5, những con dế dự đoán; 6, vì sao nó dừng; 7, mô hình của bạn; 8, qua nhiều thang đo."}
Tám chặng. Bốn chặng đầu dựng một mô hình. Bốn chặng sau hỏi bạn làm được gì với nó.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. 16 người nào thoát bệnh: những người khoẻ nhất, hay ai cũng có thể?
2. Giả sử mỗi người bệnh khỏi nhanh hơn, dưới hai ngày thay vì hai ngày rưỡi. Cuối cùng số người không hề mắc cảm nhiều hơn hay ít hơn?
3. Một bản đồ vẽ hai ga gần nhau. Trong thành phố chúng cách xa nhau. Hãy nêu một người đi tàu mà bản đồ ấy giúp, và một người bị nó đánh lừa.

Câu trả lời ở @sec:why-the-cold-stops, @sec:four-days-by-hand và @sec:a-wrong-map-that-works.
