---
title: Khớp mô hình với dữ liệu
source: content/F5-mathematical-models-in-biology/14-fitting/index.md
source_hash: "33ade9bd"
translator: agent:f5-ch14
reviewed_by: ""
---

::: figure fig:f5-14-opening-plate {fig=f5-14-opening-plate width=1 alt="Bên trái là bảy ống thuỷ tinh trong một giá gỗ, ống nào cũng có ba vòng tròn như nhau chỉ enzyme. Ống đầu có vài chấm đường, mỗi ống sau có nhiều hơn, tới ống cuối thì chật kín. Bên phải là một đồ thị với bảy chấm: tốc độ tính bằng miliđộ mỗi phút theo lượng đường tính bằng milimol mỗi lít. Các chấm lên dốc từ 8,7 tới 27 rồi đi ngang ở 36. Cạnh chấm cuối có một dấu hỏi."}
Bảy ống của năm 1913, dưới dạng hình vẽ, và bảy tốc độ đo được trong đó. Các ống chứa cùng một lượng enzyme và ngày càng nhiều đường. Tốc độ lấy từ Michaelis và Menten [@michaelis1913].
:::

Năm 1913, Leonor Michaelis và Maud Menten rót nước đường vào bảy ống, từ loãng tới đặc. Ống nào cũng nhận một liều invertase như nhau. Đó là một enzyme của nấm men, cắt đường mía ra làm hai. Họ đo xem trong mỗi ống đường bị cắt nhanh chừng nào [@michaelis1913]. Kết quả là bảy con số.

Hai người đã có sẵn một quy luật trong đầu, một đường cong đi lên rồi đi ngang. Trong quy luật ấy có hai chỗ trống, một cho tốc độ cao nhất và một cho lượng đường cho ra một nửa tốc độ đó. Chỉ những cái ống mới nói được phải điền con số nào vào.

Mô hình nào trong cuốn sách này cũng có những chỗ trống như vậy: một tốc độ tăng trưởng, một tốc độ mất đi, một chỗ ở cho chừng ấy con. Cho tới giờ, ta điền chúng vào rồi cho mô hình chạy. Chương này đi theo chiều ngược lại. Làm sao tìm được các con số của một mô hình từ dữ liệu, và ta chắc chắn về chúng tới đâu?

Nửa sau của câu hỏi là nửa khó hơn. Chương trình máy tính lúc nào cũng đưa cho bạn những con số. Nó vẫn đưa, cả khi dữ liệu chẳng nói gì về chúng.

## Mục tiêu

Sau chương này bạn có thể:

- đo xem một đường cong trượt khỏi dữ liệu bao xa, và tìm những con số cho độ lệch nhỏ nhất;
- nói vì sao một đồ thị đường thẳng cũ, tiện tay, lại cho kết quả khớp tồi;
- biến xác suất của dữ liệu thành độ hợp lí của một tham số;
- đưa ra một khoảng cho một con số được khớp, và nói khoảng ấy bỏ sót điều gì;
- nhận ra khi nào nhiều cặp số khớp tốt như nhau, và chọn phép đo tiếp theo để phân biệt chúng;
- nhận ra một con số mà không phép đếm cùng loại nào có thể cho bạn biết.

## Bạn đã sẵn sàng chưa?

Nếu chưa trả lời được, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:f5-14-ready
1. Biến trạng thái và tham số khác nhau ở đâu? (Chương 1, Mô hình dùng để làm gì.)
2. Một quần thể tăng theo $dN/dt = 0.2\,N$, thời gian tính bằng ngày. Nó bắt đầu từ 10. Sau 5 ngày nó có bao nhiêu? (Chương 3, Tốc độ thay đổi.)
3. Một enzyme có tốc độ cao nhất là 40, và đạt một nửa tốc độ ấy ở 20 đơn vị đường. Ở 20 đơn vị nó nhanh bao nhiêu, và ở 60 đơn vị? (Chương 6, Liên kết và enzyme.)
4. Một đường thẳng trượt khỏi ba điểm lần lượt $+1$, $-2$ và $+1$. Tổng bình phương các phần dư là bao nhiêu? (Tập F4, chương Đường thẳng.)
5. Đạo hàm của $\ln x$ là gì, và đạo hàm của một đường cong trơn bằng không ở đâu? (Giáo trình giải tích đầu tiên.)
:::

## Bản đồ của chương

@fig:f5-14-chapter-map vẽ con đường đi.

::: figure fig:f5-14-chapter-map {fig=f5-14-chapter-map width=0.9 alt="Một con đường với chín chặng xếp thành hai hàng, mỗi chặng có một biểu tượng nhỏ: một ống nghiệm, một đường cong có điểm thấp nhất, một đường thẳng nghiêng, một ô vuông có chấm, một thanh có hai đầu, một hình bầu dục dài và hẹp, một ô với mũi tên vào và mũi tên ra, ba vòng tròn lớn dần, và một tam giác cảnh báo."}
Chín chặng, theo thứ tự bạn sẽ gặp: @sec:seven-tubes-of-sugar, @sec:the-smallest-misfit, @sec:the-old-straight-line-plot, @sec:the-likelihood-of-what-you-saw, @sec:how-sure-of-a-fitted-number, @sec:the-valley-of-fits, @sec:births-and-deaths-in-one-count, @sec:fitting-across-scales và @sec:wrong-ideas-about-fitting.
:::

## Hãy dự đoán

Hãy viết câu trả lời ra giấy và giữ lại tờ giấy.

1. Bảy chấm của @fig:f5-14-opening-plate đi ngang ở độ cao nào? Bạn có thể nâng hay hạ độ cao ấy bao nhiêu trước khi một người bạn phản đối?
2. Bạn được giữ hai trong bảy ống, và bạn muốn biết cả tốc độ cao nhất *lẫn* điểm nửa. Hai ống nào?
3. Một đàn chim có 143 con, mười năm sau có 194 con. Trong những năm ấy có bao nhiêu chim non nhập đàn?

@sec:how-sure-of-a-fitted-number, @sec:the-valley-of-fits và @sec:births-and-deaths-in-one-count sẽ trả lời.
