---
title: Chu trình Krebs
source: content/M2-metabolism/06-the-citric-acid-cycle/index.md
source_hash: "4e1f7c87"
translator: agent:m2-ch06
reviewed_by: ""
---

::: figure fig:m2-06-opening-plate {fig=m2-06-opening-plate width=1 alt="Một ô cửa sổ ban đêm nhìn từ trong nhà, phía sau là trời xanh thẫm và tuyết rơi. Một người nhìn từ phía sau đứng ở góc dưới bên trái. Trên tấm kính bên phải có một vệt mờ tròn và nhạt do hơi thở. Trong vệt mờ một ngón tay đã vẽ một cái vòng có đầu mũi tên chạy theo chiều kim đồng hồ, với hai chấm đi vào ở trên và hai chấm đi ra ở bên phải."}
Một hơi thở trên cửa kính lạnh. Lớp mờ là nước. Chất khí đi cùng nó thì không thấy được, và nó là chuyện của chương này.
:::

Một đêm mùa đông, bạn hãy lại gần cửa sổ lạnh và hà hơi lên kính. Một vệt mờ màu xám hiện ra, và bạn có thể lấy ngón tay vẽ lên đó. Lớp mờ là nước. Trong cùng hơi thở ấy, một chất khí khác cũng rời miệng bạn, và nó không để lại dấu gì trên kính. Đó là carbon dioxide.

Có thể sáng nay một trong những nguyên tử carbon ấy còn nằm trong miếng bánh mì của bạn. Giờ nó ở trong phòng, gắn với hai nguyên tử oxygen. Ở đâu đó trong người bạn, một enzyme đã cắt nó khỏi nguyên tử carbon láng giềng cuối cùng.

Trong thời gian đọc trang này, bạn thở ra hơn một nghìn tỉ tỉ phân tử như thế. **Phản ứng nào đã tạo ra chỗ carbon dioxide ấy?**

Ba phản ứng tạo ra gần như tất cả. Một phản ứng đứng ở cửa của một cái vòng gồm tám phản ứng, và hai phản ứng đứng trong vòng. Bánh mì và bơ đều tới cái vòng này dưới cùng một dạng, một mẩu có hai nguyên tử carbon. Hai nguyên tử carbon đi vào, và hai nguyên tử rời đi dưới dạng khí.

Trông như thể hai nguyên tử đi vào chính là hai nguyên tử đi ra. Đoán như thế là sai. Các nhà hoá sinh đã đánh dấu các nguyên tử và thấy một điều lạ hơn, mà cũng có trật tự hơn. Trong chương này bạn đi theo hai nguyên tử carbon đánh dấu quanh vòng cho tới khi chúng biến mất. Bạn cần một cây bút chì, một đồng xu và một chút kiên nhẫn.

Cái vòng ấy tên là chu trình Krebs, theo tên một trong những người tìm ra nó, và còn gọi là chu trình citric acid. Bài báo mô tả nó năm 1937 lúc đầu được gửi tới một tạp chí nổi tiếng, và tạp chí ấy không còn chỗ cho nó.

## Mục tiêu

Sau chương này bạn có thể:

- nói ba phản ứng nào tạo ra carbon dioxide trong hơi thở của bạn, và vì sao một nguyên tử carbon rời ra ở đó mà không ở chỗ khác;
- đi theo pyruvate qua phức hợp pyruvate dehydrogenase, kể tên năm kẻ trợ giúp và những vitamin đứng sau bốn trong số đó;
- vẽ chu trình Krebs theo chiều kim đồng hồ, với những gì đi vào và những gì đi ra ở mỗi bước;
- nói vì sao một nhóm acetyl được đốt trong một cái vòng chứ không bị cắt đôi;
- tính xem một nguyên tử carbon đánh dấu còn lại bao nhiêu phần sau một số lượt bất kì, và chứng minh điều ấy;
- giải thích làm sao một phân tử có hai nhánh bằng nhau có thể được giữ theo cách khiến hai nhánh không còn như nhau;
- nói những phân tử nào được lấy ra khỏi vòng, vòng được làm đầy lại ra sao, và vì sao nó dừng khi không có oxygen.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời nằm ở đầu phần lời giải.

::: check chk:m2-06-ready
1. Trong acetyl-CoA, nhóm acetyl treo vào một nguyên tử của coenzyme A. Đó là nguyên tử nào, và vì sao nhóm này dễ chuyển sang một phân tử khác? (Tập F3, Sự chuyển nhóm acyl.)
2. Carbon dioxide rời khỏi một phân tử và để lại một cặp electron. Thiamine diphosphate làm gì với cặp ấy? (Tập M1, Những kẻ trợ giúp.)
3. Malonate làm chậm enzyme succinate dehydrogenase bằng cách nào? (Tập M1, Chặn một enzyme.)
4. Năng lượng tự do chuẩn của một phản ứng là \qty{+30}{kJ/mol}. Phản ứng ấy có thể chạy theo chiều thuận trong tế bào không? (Tập F2, Chiều hướng.)
5. Pyruvate được đốt trong phòng nào của tế bào? (Tập C1, Các trạm năng lượng.)
:::

## Bản đồ của chương

@fig:m2-06-chapter-map cho thấy lối đi. Mục 1 cân *một hơi thở*. Mục 2 xem *một cánh tay* mang hai carbon. Mục 3 đi một lượt quanh *cái vòng*. Mục 4 hỏi *carbon của ai* rời đi, và Mục 5 kể *người ta tìm ra cái vòng thế nào*. Ở Mục 6 các bộ phận đi *ra*, và những bộ phận khác đi *vào*.

::: figure fig:m2-06-chapter-map {fig=m2-06-chapter-map width=1 alt="Bên trái là tấm bản đồ chuyển hoá nhỏ màu xám, với đoạn đường từ pyruvate tới acetyl-CoA và cái vòng bên dưới có màu. Bên phải là sáu ô có đánh số xếp thành hai hàng. 1 một hơi thở: ba phân tử carbon dioxide, mỗi phân tử là một đĩa đặc giữa hai đĩa rỗng. 2 một cánh tay: một quả cầu với một cánh tay ở ba vị trí. 3 tám bước: một cái vòng với tám chấm. 4 carbon của ai: bốn đĩa xếp thành cột, hai đĩa giữa đầy một nửa. 5 tìm ra thế nào: hai đường cong đi lên. 6 ra và vào: một cái vòng với hai mũi tên đứt nét đi ra và một mũi tên đậm đi vào."}
Trái: chỗ của chương này trên bản đồ của tập. Phải: lối đi qua chương. Các con số là số của các mục.
:::

## Dự đoán

Hãy viết câu trả lời của bạn ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Trong một ngày chỉ ngồi, một người thở ra bao nhiêu carbon dioxide: khoảng mười gam, khoảng một trăm gam, hay hơn nửa kilôgam?
2. Một nhóm acetyl đi vào vòng, và cả hai nguyên tử carbon của nó đều được đánh dấu. Hai phân tử carbon dioxide rời đi trong lượt thứ nhất. Bao nhiêu phân tử trong đó mang dấu: không, một hay hai?
3. Không bước nào của vòng dùng khí oxygen. Điều gì xảy ra với cái vòng trong một tế bào không có oxygen: nó cứ chạy, chạy ngược hay dừng lại?

@sec:carbon-in-your-breath trả lời câu hỏi thứ nhất, @sec:whose-carbon-leaves-first câu thứ hai, và @sec:parts-taken-out-and-put-back câu thứ ba.
