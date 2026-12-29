---
title: Công tắc
source: content/F5-mathematical-models-in-biology/07-switches/index.md
source_hash: "4c6c38e8"
translator: agent:f5-ch07
reviewed_by: ""
---

::: figure fig:f5-07-opening-plate {fig=f5-07-opening-plate width=1 alt="Hai cây gia đình của vi khuẩn nằm cạnh nhau trong một khung ghi cùng một chất lỏng. Bên trái, ghi bật, một vi khuẩn tô đầy chia thành hai, bốn rồi tám vi khuẩn tô đầy. Bên phải, ghi tắt, một vi khuẩn để trống chia thành hai, bốn rồi tám vi khuẩn để trống."}
Hai vi khuẩn có cùng bộ gene sống trong cùng một chất lỏng. Một con từng gặp tín hiệu mạnh, con kia thì chưa. Con thứ nhất sinh ra một gia đình tế bào đầy, con thứ hai sinh ra một gia đình tế bào rỗng. Trong một thí nghiệm năm 1957, trạng thái của một bình kéo dài 180 thế hệ [@novick1957]. Hình vẽ cho thấy ba thế hệ.
:::

Bấm chuông cửa thì chuông reo. Nhấc ngón tay ra, chuông ngừng. Bấm công tắc của một ngọn đèn rồi nhấc ngón tay ra: đèn vẫn sáng. Chuông cửa đi theo tín hiệu của nó. Ngọn đèn thì nhớ tín hiệu.

Một tế bào sống làm được cả hai. Nhiều gene của nó hoạt động như chuông cửa: chúng tạo ra một protein khi có tín hiệu và ngừng khi tín hiệu mất. Một số gene hoạt động như ngọn đèn. Trứng ếch nhận tín hiệu một lần, chín, và không quay lại. Một vi khuẩn từng gặp nhiều một tín hiệu nào đó có thể giữ bộ dụng cụ dùng cho một loại đường. Nó còn trao bộ dụng cụ ấy cho các tế bào con, trong một chất lỏng mà ở đó những vi khuẩn khác không bao giờ tạo ra chúng.

Với ngọn đèn, nguyên nhân rất rõ: cái cần gạt có hai chỗ để nằm yên, và một lò xo đẩy nó vào chỗ này hoặc chỗ kia. Tế bào không có cần gạt. Protein của nó trôi trong nước. Mỗi phân tử bị pha loãng khi tế bào lớn lên hoặc bị phân huỷ, và phân tử mới thế chỗ. Ở một vi khuẩn đang sinh trưởng, sau một ngày gần như không còn bản sao cũ nào. Vậy trí nhớ nằm ở đâu?

Chương này đi tìm nó bằng một phương trình và một cây bút chì. Ta đi từ một bình vi khuẩn đến một công tắc do con người dựng lên, rồi đến trứng của một con ếch. Ở chỗ nào câu hỏi cũng như nhau: *làm sao một tế bào giữ được trạng thái bật hoặc tắt sau khi tín hiệu đã mất?*

## Mục tiêu

Sau chương này bạn có thể:

- giải thích vì sao giá trị trung bình của một bình không phân biệt được các tế bào bật một nửa với một hỗn hợp tế bào đầy và tế bào rỗng, và nêu một phép thử phân biệt được;
- tìm một vòng điều hoà ngược trong một hình vẽ gồm các ô và mũi tên, và xác định dấu của nó bằng cách đếm dấu trừ;
- tìm các trạng thái dừng của một công tắc từ bảng lượng tạo ra và lượng mất đi, và nói trạng thái nào ổn định;
- nói một vòng cần gì để giữ được trí nhớ, và tính xem khi nào trí nhớ mất;
- đưa một tín hiệu lên rồi xuống trên giấy, và đọc hai ngưỡng;
- xét từ một thí nghiệm xem tế bào có nhớ hay chỉ chậm.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu chưa trả lời được, hãy đọc nơi ghi sau câu hỏi. Đáp án nằm ở đầu phần lời giải.

::: check chk:f5-07-ready
1. Trong phương trình $dx/dt = k - g\,x$, chữ $x$ đếm số bản sao của một protein. Hai số hạng ở vế phải nói gì bằng lời? (Chương 3, Tốc độ thay đổi.)
2. Protein này dừng ở $x$ nào khi $k$ là 60 bản sao mỗi giờ và $g$ là 0,5 mỗi giờ? (Chương 3, Tốc độ thay đổi.)
3. Tốc độ thay đổi dương ở hơi dưới một trạng thái dừng và âm ở hơi trên nó. Trạng thái ấy có ổn định không? (Chương 5, Đường pha và mặt phẳng pha.)
4. Ở điểm nửa của một đường cong Hill, đáp ứng lớn bao nhiêu so với đáp ứng lớn nhất? (Chương 6, Liên kết và enzyme.)
5. Giải $u^2 - 2.5\,u + 1 = 0$. (Toán phổ thông.)
:::

## Bản đồ của chương

@fig:f5-07-chapter-map cho thấy đường đi. Bạn bắt đầu với một phép đo lạ, tìm ra vòng nằm sau nó, và biến vòng ấy thành một phương trình. Sau đó bạn thử phương trình với ba công tắc sống.

::: figure fig:f5-07-chapter-map {fig=f5-07-chapter-map width=0.95 alt="Sáu điểm dừng xếp thành hai hàng, nối bằng mũi tên: một chiếc bình có vi khuẩn tô đầy và vi khuẩn để trống, một vòng mang dấu cộng, một viên bi nằm ở một trong hai thung lũng, một đường cong đi lên ở một bên và đi xuống ở bên kia, hai ô chặn lẫn nhau, và một quả trứng trước và sau khi chín."}
Sáu điểm dừng: một phép đo, ba mục dựng và thử ý tưởng, rồi hai công tắc nữa.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp. Một dự đoán sai cũng có ích: bạn sẽ nhận ra lúc mình đổi ý.

1. Một protein giúp tạo ra thêm chính nó. Một tín hiệu khởi động nó từ con số không. Một tế bào nhận tín hiệu trong một giờ rưỡi, tế bào thứ hai nhận cùng tín hiệu ấy trong hai giờ. Một ngày sau, bạn thấy gì trong hai tế bào?
2. Tín hiệu yếu để tế bào ở trạng thái tắt, tín hiệu mạnh bật nó lên. Bây giờ bạn hạ tín hiệu từ từ. Tế bào tắt ở đúng cường độ mà nó đã bật, ở cường độ cao hơn, hay ở cường độ thấp hơn?

@sec:two-stable-states-of-a-switch trả lời câu thứ nhất, và @sec:the-way-up-is-not-the-way-down trả lời câu thứ hai.
