---
title: Cắt đôi phân tử đường
source: content/M2-metabolism/04-splitting-sugar/index.md
source_hash: "7e6a3d37"
translator: agent:m2-ch04
reviewed_by: ""
---

::: figure fig:m2-04-opening-plate {fig=m2-04-opening-plate width=1 alt="Ba hồng cầu, gập lại như những chiếc dù, nối đuôi nhau đi qua một mạch máu hẹp. Một hình sáu cạnh là glucose đi vào một tế bào, và hai chuỗi ba carbon rời khỏi nó. Một ô cửa tròn cho thấy bên trong: haemoglobin hình tròn xếp chật và không có ti thể nào. Một thanh đánh dấu năm micrômét."}
Hồng cầu trong một mạch máu hẹp hơn chính chúng. Glucose đi vào, và số phân tử lactate đi ra nhiều gấp đôi. Ô cửa cho thấy haemoglobin xếp chật, và không có ti thể. Tế bào và mạch máu vẽ theo thanh tỉ lệ, còn các phân tử thì vẽ to hơn thật rất nhiều.
:::

Một hồng cầu gặp một mạch máu quá hẹp đối với nó. Nó gập lại, trượt qua, rồi bật về hình cũ ở phía bên kia. Nó chở được tới một tỉ phân tử oxygen [@dalessandro2023], và không đốt một phân tử nào cho chính mình.

Nó cũng không thể đốt. Khi chín, hồng cầu bỏ đi nhân và các [[mitochondrion>|ti thể]] của mình. Một tế bào cơ của bạn làm ra phần lớn [[atp>|ATP]] trong ti thể, với oxygen. Hồng cầu không có ti thể, vậy mà lúc nào nó cũng cần ATP. Các bơm trong màng của nó đẩy sodium ra và kéo potassium vào. Toàn bộ số ATP ấy đến từ một nguồn duy nhất: tế bào lấy glucose từ máu và bẻ mỗi phân tử thành hai nửa [@dalessandro2023; @vanwijk2005].

Hãy nghĩ xem chuyện này lạ đến đâu. Đường cho năng lượng khi nó cháy, và muốn cháy thì cần oxygen. Ở đây không dùng oxygen, và cũng không có carbon dioxide nào đi ra. Hai phân tử lactic acid gộp lại có đúng những nguyên tử của một phân tử glucose. Hồng cầu đã dời các nguyên tử của đường sang chỗ mới, và lấy phần chênh lệch để trả các khoản chi của mình.

Nó làm việc này trong mười bước nhỏ tới pyruvate, và thêm một bước nữa tới lactate. Gần như mọi tế bào mà bạn kể tên được đều có mười bước ấy: nấm men trong bột bánh, một chiếc lá ban đêm, bắp chân của người đang chạy.

**Làm sao một tế bào kiếm được ATP chỉ bằng cách dời các nguyên tử của đường sang chỗ mới, mà không cần chút oxygen nào?**

## Mục tiêu

Sau chương này bạn có thể:

- đi theo từng carbon của glucose qua mười bước, và nói nó kết thúc ở đâu;
- nói vì sao tế bào trả hai ATP trước khi kiếm được chút nào, và đếm xem còn lại bao nhiêu;
- kể từng bước một enzyme bắt lấy năng lượng của một phản ứng oxi hoá và giữ nó trong một phosphate như thế nào;
- viết một con đường chuyển hoá thành một bảng số, và tìm trong đó những tổng không thể thay đổi;
- từ các nồng độ đo được, tính xem một bước ở cách cân bằng bao xa;
- dự đoán điều gì xảy ra với nhịp của con đường khi tế bào dùng nhiều ATP hơn.

## Bạn đã sẵn sàng chưa?

Nếu một câu chưa trả lời được, hãy đọc lại nơi được nêu sau câu hỏi.

::: check chk:m2-04-ready
1. Một phản ứng có $Q$ nhỏ hơn $K$. Nó chạy theo chiều nào, và $\Delta G$ mang dấu gì? (Tập F2, Chương 13.)
2. Một bước có $\Delta G$ dương được ghép cặp với phản ứng thuỷ phân ATP. Khi nào thì cả cặp chạy được? (Tập F2, Chương 11.)
3. Hexokinase làm gì khi glucose rơi vào khe của nó? (Tập M1, Chương 10.)
4. NAD lấy một hydride từ một phân tử. Hydride là gì, và nó mang bao nhiêu electron? (Tập F3, Chương 14.)
5. Một sản phẩm aldol bị cắt làm hai. Nhìn từ liên kết bị đứt, nhóm C=O phải đứng ở đâu? (Tập F3, Chương 12.)
:::

## Bản đồ của chương

@fig:m2-04-chapter-map chỉ đường đi. Trước hết bạn thấy cả mười bước trên một trang. Rồi bạn đi qua chúng trong bốn màn: trả, cắt, thu, và trao lại. Sau đó bạn mở sổ sách của nguyên tử và điện tích. Ở cuối chương bạn đo xem mỗi bước dốc đến đâu trong một hồng cầu sống.

::: figure fig:m2-04-chapter-map {fig=m2-04-chapter-map width=1 alt="Bên trái, bản đồ chuyển hoá với con đường từ glucose tới pyruvate được tô màu. Bên phải, sáu hình tròn nối nhau bằng mũi tên. Mười bước: một cái thang mười bậc. Trả: một đồng xu và một vòng đường. Cắt: một chuỗi sáu đĩa bị cắt ở giữa. Thu: một đồng xu đi ra từ một chuỗi ngắn. Sổ sách: một bảng gồm các dấu cộng và trừ. Nhịp: một cầu thang có một bậc cao."}
Bên trái, chỗ của chương này trên bản đồ của cả tập. Bên phải, đường đi qua chương trong sáu chặng.
:::

## Dự đoán

Hãy viết ra câu trả lời cho ba câu hỏi này, và giữ tờ giấy lại.

1. Một tế bào cần ATP. Bước đầu tiên của con đường làm gì với ATP: làm ra một ít, dùng một ít, hay không đụng tới?
2. Bạn đánh dấu một carbon của glucose, carbon thứ nhất, rồi đưa đường ấy cho nấm men. Nấm men làm ra rượu và carbon dioxide. Bạn tìm thấy dấu ở đâu: trong rượu, trong khí, hay ở cả hai?
3. Trong một hồng cầu sống, bao nhiêu trong mười bước ở xa cân bằng: một, ba hay cả mười?

Các câu trả lời nằm ở @sec:pay-first-with-two-atp, @sec:six-carbons-become-two-times-three và @sec:three-steps-set-the-pace.
