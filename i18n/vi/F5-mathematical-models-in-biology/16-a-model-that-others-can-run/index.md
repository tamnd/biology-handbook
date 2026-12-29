---
title: Mô hình mà người khác chạy được
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/index.md
source_hash: "09e64433"
translator: agent:f5-ch16
reviewed_by: ""
---

::: figure fig:f5-16-opening-plate {fig=f5-16-opening-plate width=1 alt="455 dấu nhỏ xếp thành 13 hàng, mỗi hàng 35, mỗi dấu là một mô hình đã công bố mà có người thử chạy. 233 dấu đầu là chấm đặc, tên là chạy đúng như đã in. 40 dấu tiếp theo là chấm đặc một nửa, tên là chạy sau khi được sửa. 13 dấu tiếp theo là vòng tròn có chấm, tên là chạy nhờ các tác giả giúp. 169 dấu cuối là dấu chéo, tên là không chạy."}
455 mô hình đã công bố về các vật sống. Mỗi dấu là một mô hình mà có người đã thử chạy lại từ bài báo [@tiwari2021]. Hãy đếm các dấu chéo trong một cột, và bạn hình dung được cả bức tranh.
:::

Trên bàn bạn có một bài báo. Nó viết về một tế bào phân chia, và ở giữa trang là một đường cong lên xuống như một con sóng chậm. Bên dưới là tám phương trình và một bảng số. Bạn gõ chúng vào máy tính rồi bấm nút. Không có con sóng nào. Đường cong rơi xuống số không rồi nằm yên ở đó.

Ai đã nhầm? Bạn đọc sai một dấu chăng? Hay là các tác giả? Hay còn thiếu một con số mà ai trong phòng thí nghiệm của họ cũng biết? Bạn viết một lá thư, và không ai trả lời.

Chuyện này xảy ra thường xuyên. Krishna Tiwari và cộng sự đã thử chạy lại 455 mô hình đã công bố, và @fig:f5-16-opening-plate cho thấy kết quả [@tiwari2021].

Một mô hình mà không ai khác chạy được chỉ là câu chuyện về một mô hình. Bạn không thử được nó, không sửa được nó và không dựng tiếp lên nó được. Qua 15 chương, bạn đã học cách vẽ mô hình, giải, khớp và nghi ngờ chúng. Còn lại một việc. **Bạn phải trao lại những gì để một người lạ có được cùng bức tranh?** Nó ít hơn bạn sợ: tất cả nằm vừa trên một tờ giấy. Bạn sẽ dựng lại một mô hình năm 1919 đã được bàn giao tốt, và cuối cùng bàn giao một mô hình của chính mình.

## Mục tiêu

Sau chương này bạn có thể:

- nói chạy lại một mô hình có nghĩa là gì, và không có nghĩa là gì;
- dựng lại một mô hình đã công bố từ trang in, và tìm chỗ đầu tiên mà bạn lệch đi;
- chọn những giá trị kiểm tra cho người lạ thấy một lỗi;
- nói vì sao cùng một quy tắc có thể cho hai đáp số trên hai máy;
- đọc những dòng chính của một tệp mô hình, và chọn một giấy phép;
- dựng, kiểm tra, khớp và bàn giao một mô hình nhỏ.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi.

::: check chk:f5-16-ready
1. Biến trạng thái khác tham số ở chỗ nào? (Chương 1, Mô hình dùng để làm gì.)
2. Trong $\mathrm{d}N/\mathrm{d}t = rN(1 - N/K)$, quần thể tăng nhanh nhất ở $N$ nào? (Chương 4, Giới hạn của tăng trưởng.)
3. Lôgarit thập phân của 1 000 là bao nhiêu, và lôgarit tự nhiên của nó là bao nhiêu? (Toán 3.0, Tập N1.)
4. Mười điểm đo lúc đầu nằm trên đường cong đã khớp, rồi tất cả nằm dưới, rồi lại tất cả nằm trên. Kiểu xếp ấy cho bạn biết điều gì? (Chương 15, Phê phán mô hình.)
5. Bạn đọc một con số trong sách. Trước khi dùng nó, bạn còn phải biết gì nữa? (Tập F1, Những chữ số trung thực.)
:::

## Bản đồ của chương

@fig:f5-16-chapter-map cho thấy đường đi.

::: figure fig:f5-16-chapter-map {fig=f5-16-chapter-map width=1 alt="Một con đường với chín chặng trên hai hàng, mỗi chặng có một hình vẽ nhỏ. Dưới tiêu đề hỏng ở đâu: 1, một nửa không chạy; 2, hoa hướng dương 1919; 3, giá trị kiểm tra; 4, một cái máy khác. Dưới tiêu đề cần trao lại những gì: 5, tệp cho máy; 6, giấy phép; 7, mô hình của bạn; 8, qua nhiều thang đo; 9, ý nghĩ sai."}
Chín chặng. Bốn chặng đầu tìm xem một mô hình hỏng ở đâu trên đường đến với người lạ. Các chặng còn lại làm ra một mô hình đến được nơi.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Vì sao phần lớn các dấu chéo trong @fig:f5-16-opening-plate không chạy: toán sai, hay thiếu một thứ gì đó?
2. Các tác giả của 90 mô hình đã được hỏi xin giúp đỡ. Bao nhiêu người trả lời?
3. Hai người chạy cùng một tệp với cùng một quy tắc trên hai máy tính. Họ có thể ra hai kết quả không?

Câu trả lời ở @sec:half-of-the-models-would-not-run và @sec:the-same-rule-on-another-machine.
