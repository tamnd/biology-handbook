---
title: Đường pha và mặt phẳng pha
source: content/F5-mathematical-models-in-biology/05-phase-lines-and-planes/index.md
source_hash: "965b61ab"
translator: agent:f5-ch05
reviewed_by: ""
---

::: figure fig:f5-05-opening-plate {fig=f5-05-opening-plate width=1 alt="Bên trái là hình vẽ hai hàng, mỗi hàng bảy giếng tròn, cho các ngày từ 0 tới 6. Ở hàng trên các giếng nhạt dần, ở hàng dưới các giếng sẫm dần. Bên phải là một đồ thị có một đường cho mỗi hàng, với trục logarit từ 100 tới 100 000 tế bào trong một micrôlít. Một đường đi xuống từ 300 tới 122. Đường kia đi lên từ 600 tới 15 236. Một mức vẽ bằng đứt nét ở 430 nằm giữa hai điểm đầu."}
Hai mẻ nấm men sống bằng đường ăn, là hình vẽ, và phép tính của chúng tôi về mật độ của chúng với các tốc độ tăng trưởng trong bài báo [@sanchezgore2013]. Trục bên phải là trục logarit. Một mẻ bắt đầu dưới mức vẽ bằng đứt nét và một mẻ bắt đầu trên mức ấy.
:::

Có người cho một ít men bánh mì vào hai giếng của một khay nhựa. Cả hai giếng chứa cùng một thứ nước đường ấm. Mỗi ngày một lần, một giọt nhỏ từ mỗi giếng được chuyển sang nước đường mới, phần còn lại đổ đi. Chỉ con số đầu tiên là khác: một giếng bắt đầu với 300 tế bào trong mỗi micrôlít, giếng kia với 600.

Sau sáu ngày giếng thứ hai đục, với hơn 15 000 tế bào trong một micrôlít. Giếng thứ nhất gần như trong. Nấm men trong đó đang chết dần, ngày này qua ngày khác, ngay giữa thức ăn. @fig:f5-05-opening-plate cho thấy phép tính của chúng tôi. Trong phòng thí nghiệm những mẻ như vậy cũng làm đúng thế: chúng sụp đổ hoặc lắng lại ở một con số cao, và điểm xuất phát quyết định chuyện nào xảy ra [@sanchezgore2013].

Đâu đó giữa 300 và 600 phải có một ranh giới mà không ai vẽ lên khay. Làm sao bạn tìm ra nó? Bạn có thể chạy lại phép tính từ một trăm điểm xuất phát. Nhưng có một lối ngắn hơn, và đó là câu hỏi của chương này: làm sao thấy được một hệ đi về đâu mà không giải các phương trình của nó?

Lối ấy là một bức tranh có mũi tên: một đường thẳng cho một con số, và một tấm bản đồ cho hai con số.

## Mục tiêu

Sau chương này bạn có thể:

- biến phương trình của một con số đang thay đổi thành một đường thẳng có mũi tên, và đọc từ đó mỗi điểm xuất phát kết thúc ở đâu;
- dựa vào một độ dốc để nói một điểm nghỉ hút hay đẩy, và nhanh đến mức nào;
- giải thích vì sao một số quần thể có kích thước tới hạn, và nói bằng chứng nào cho thấy điều đó;
- vẽ các mũi tên và các đường nullcline cho hai con số, từng bước một;
- dùng bốn độ dốc để thử xem một điểm nghỉ trong mặt phẳng có ổn định không;
- đọc một mặt phẳng pha được đo thật, và nêu tên những gì nó bỏ qua.

## Bạn đã sẵn sàng chưa?

Nếu chưa trả lời được câu nào, hãy đọc lại chỗ được nêu tên sau câu hỏi đó.

::: check chk:f5-05-ready
1. Một cái ao có 200 con ốc, và mỗi con ốc thêm 0,5 con ốc mỗi tháng. Vậy mỗi tháng thêm bao nhiêu con? (Tập F1, chương Tăng trưởng.)
2. Điểm bất động của một quy tắc theo bước là gì, và khi nào nó hút? (Chương 2, Những bước rời rạc.)
3. Nói bằng lời thì $\frac{dN}{dt} = -3$ có nghĩa gì, nếu $N$ đếm số chim và $t$ đếm số ngày? (Chương 3, Tốc độ thay đổi.)
4. Một đại lượng tuân theo $\frac{dx}{dt} = -0.5\,x$. Đồ thị của nó trông thế nào? (Chương 3, Tốc độ thay đổi.)
5. Trong phương trình logistic, thừa số $1 - N/K$ làm gì khi $N$ ở gần $K$? (Chương 4, Giới hạn của tăng trưởng.)
:::

## Bản đồ của chương

@fig:f5-05-chapter-map cho thấy lối đi. Ba chặng đầu cần một con số, và bốn chặng tiếp theo cần hai.

::: figure fig:f5-05-chapter-map {fig=f5-05-chapter-map width=0.9 alt="Một con đường với chín chặng trên hai hàng, mỗi chặng có một biểu tượng nhỏ: một đường thẳng với hai mũi tên gặp nhau, một tiếp tuyến trên đường cong đi xuống, một vòng tròn rỗng giữa hai mũi tên, một điểm với một mũi tên trong mặt phẳng, hai đường cắt nhau, một đường xoắn ốc, hai loại tế bào nấm men, ba vòng tròn lớn dần và một tam giác cảnh báo."}
Chín chặng, theo thứ tự bạn gặp: @sec:a-phase-line-for-a-pond, @sec:the-slope-where-change-stops, @sec:a-critical-size-for-yeast-and-moths, @sec:two-numbers-make-a-phase-plane, @sec:nullclines-step-by-step, @sec:stability-in-the-phase-plane, @sec:makers-and-takers-in-the-phase-plane, @sec:phase-lines-across-scales và @sec:phase-lines-wrong-ideas.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy và giữ tờ giấy lại.

1. Một đàn chim có chỗ cho 400 cặp. Nó tăng khi có trên 50 cặp và giảm khi có dưới 50 cặp. Hãy vẽ số cặp theo thời gian cho các điểm xuất phát 48, 52 và 450.
2. Một loài hoa chỉ có một loài ong, và loài ong chỉ có một loài hoa. Khởi đầu với ít cây có thành công được không, nếu có nhiều ong?

@sec:a-critical-size-for-yeast-and-moths trả lời câu thứ nhất, và @sec:nullclines-step-by-step trả lời câu thứ hai.
