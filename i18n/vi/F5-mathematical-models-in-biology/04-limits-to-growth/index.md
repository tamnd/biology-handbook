---
title: Giới hạn của tăng trưởng
source: content/F5-mathematical-models-in-biology/04-limits-to-growth/index.md
source_hash: "b444983f"
translator: agent:f5-ch04
reviewed_by: ""
---

::: figure fig:f5-04-opening-plate {fig=f5-04-opening-plate width=1 alt="Hình vẽ một cái ao. Nửa bên trái của mặt nước phủ một thảm những đĩa nhỏ màu xanh, nửa bên phải để trống. Một vòng tròn ở bên phải cho thấy một cây bèo phóng to: một cánh bèo dẹt hình bầu dục, bên cạnh có một cánh bèo con nhỏ hơn, và một sợi rễ mảnh buông xuống nước."}
Một cái ao bị bèo tấm phủ một nửa. Mỗi cây là một cánh bèo dẹt màu xanh, dài vài milimét, có một sợi rễ trong nước. Cánh bèo mới nảy ra từ bên cạnh nó. (Đây là hình vẽ; các cây bèo to quá so với cái ao.)
:::

Có một câu đố cũ về một cái ao bèo tấm. Mỗi ngày mảng xanh rộng gấp đôi, và tới ngày thứ 30 thì ao đầy. Ao đầy một nửa vào ngày nào? Nhiều người muốn đáp là ngày 15. Câu trả lời là ngày 29. Vào ngày 25, bèo mới phủ 3 phần trăm mặt nước.

Câu đố cho thấy sự nhân đôi nhanh tới mức nào. Nhưng nó giấu đi một điều. Nó bảo rằng từ ngày 29 sang ngày 30 bèo vẫn nhân đôi như trong tuần đầu, khi mỗi cây có cả cái ao cho mình. Hãy nhìn xuống một cái ao đầy, và bạn sẽ thấy những cánh bèo nằm chồng lên nhau. Cánh ở dưới không có ánh sáng. Những cây ấy có còn nhân đôi trong một ngày không? Và nếu không, chúng bắt đầu chậm lại từ lúc nào? Chương này hỏi vì sao tăng trưởng dừng lại, và dừng ở đâu. Nó biến câu trả lời thành một phương trình, thử phương trình ấy trên nấm men, rồi xem chính phương trình ấy thất bại.

## Mục tiêu

Sau chương này bạn có thể:

- viết phương trình logistic từ một câu chuyện về chỗ trống, và nói được mỗi số hạng làm gì;
- thử trên một bảng số liệu xem tăng trưởng của mỗi cá thể có giảm theo đường thẳng khi chen chúc hay không;
- nói được vì sao cả quần thể tăng nhanh nhất ở một nửa mức trần;
- giải phương trình từng bước một, và dùng nghiệm để tìm một con số hay một khoảng thời gian;
- giải thích mức trần được làm từ những gì, và vì sao nó dời chỗ khi điều kiện thay đổi;
- dùng số liệu cho thấy vì sao khớp tốt không chứng minh được mô hình và không cho một dự báo an toàn;
- lên kế hoạch và đọc kết quả một thí nghiệm ở nhà với một cốc chen chúc và một cốc thưa.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu này trước. Nếu câu nào chưa trả lời được, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:f5-04-ready
1. Một mảng bèo rộng gấp đôi sau mỗi hai ngày. Tốc độ tăng trưởng của mỗi cây trong một ngày là bao nhiêu? (Tập F1, phần tăng trưởng.)
2. Trong một sơ đồ ô, mũi tên liền có nghĩa gì, và mũi tên đứt nét có nghĩa gì? (Chương 1 của tập này.)
3. Một quần thể có 100 cá thể, và mỗi bước nhân nó với 1,2. Sau hai bước có bao nhiêu cá thể? (Chương 2 của tập này.)
4. Nói bằng lời thì $dN/dt = rN$ nói gì, và đường cong nào tuân theo nó? (Chương 3 của tập này.)
5. Một thứ mất đi với tốc độ $g$ cho mỗi đơn vị đang có. Sau thời gian $t$ còn lại bao nhiêu? (Chương 3 của tập này.)
:::

## Bản đồ của chương

@fig:f5-04-chapter-map vẽ con đường đi. Trước hết bạn dựng phương trình, thử nó và giải nó. Rồi tới các đối thủ và những lần thất bại của nó, và cuối cùng bạn tự nuôi lấy số liệu của mình.

::: figure fig:f5-04-chapter-map {fig=f5-04-chapter-map width=1 alt="Một con đường có bảy chặng xếp thành hai hàng, mỗi chặng có một hình vẽ nhỏ: một cái đĩa với những đĩa xanh nhỏ, một bình nấm men, một đường cong hình vòm, một đường cong chữ S dưới một đường đứt nét, ba đường cong tách nhau ra, những chấm vượt lên trên một đường đứt nét, và một cái cốc với những đĩa xanh nhỏ."}
Bảy chặng dừng. Bốn chặng đầu làm ra một mô hình và tìm đường cong của nó. Ba chặng cuối hỏi bạn được tin nó tới đâu.
:::

## Hãy dự đoán

Hãy viết câu trả lời cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ lại tờ giấy.

1. Một cái bình có thức ăn đủ cho nhiều nhất 660 đơn vị nấm men. Nấm men trong cả bình tăng nhanh nhất vào lúc nào: gần lúc đầu, khi mỗi tế bào có nhiều thức ăn, ở khoảng giữa, hay gần lúc cuối, khi có nhiều tế bào nhất?
2. Bạn có bảy số đọc đầu tiên của nấm men, mỗi giờ một số. Một đường cong chữ S trơn tru đi qua chúng với độ lệch rất nhỏ. Đường cong ấy cho bạn biết lượng nấm men cuối cùng chính xác tới đâu: sai không quá 10 phần trăm, sai không quá 2 lần, hay không cho biết gì?

@sec:reading-the-logistic-equation trả lời câu thứ nhất, và @sec:rivals-that-fit-as-well trả lời câu thứ hai.
