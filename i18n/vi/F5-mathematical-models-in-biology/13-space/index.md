---
title: Không gian
source: content/F5-mathematical-models-in-biology/13-space/index.md
source_hash: "e04b9d30"
translator: agent:f5-ch13
reviewed_by: ""
---

::: figure fig:f5-13-opening-plate {fig=f5-13-opening-plate width=1 alt="Khung a, một bản đồ có sáu đường bao lồng vào nhau quanh một chấm gần Praha, cho các năm 1905, 1909, 1911, 1915, 1920 và 1927, cùng một thanh dài 100 km. Khung b, một con cá chim con dài 2 cm có ba sọc nhạt, và một con lớn hơn dài 5 cm có ba sọc rộng và ba sọc hẹp."}
Hai hoa văn trong không gian. (a) Chuột xạ hương đã lan xa chừng nào quanh Praha trong sáu năm khác nhau, vẽ từ bản đồ mở của @shanafelt2023data. (b) Một con cá chim con có ba sọc nhạt, và khi dài gấp đôi thì nó có sáu. Hình vẽ, với số sọc lấy từ @painter1999 và @crampin2002.
:::

Năm 1905, gần thị trấn nhỏ Dobříš, phía nam Praha, vài con chuột xạ hương thoát ra ngoài. Chuột xạ hương (*Ondatra zibethicus*) là một con vật bơi giỏi, lông nâu, đuôi dẹt. Thân nó dài chừng bằng cẳng tay bạn, và quê nó ở Bắc Mỹ. Ở Bohemia trước đó chưa ai thấy con nào.

Chúng đào hang vào bờ ao và sinh con. Hai năm sau, đã có chuột xạ hương ở cách đó 14 kilômét. Đến năm 1927, chúng sống trên 200 000 kilômét vuông của Trung Âu, với Dresden, München và Viên nằm bên trong đường bao.

Không con chuột nào có kế hoạch băng qua châu Âu. Một con non rời nhà theo một hướng nào đó, tìm được một cái ao rồi ở lại. Vậy mà rìa vùng đất của chúng cứ tiến ra ngoài năm này qua năm khác, với nhịp gần như không đổi. Trong @fig:f5-13-opening-plate (a), các đường bao nằm lồng vào nhau như vòng gỗ của một thân cây.

Một con cá chim con ở rạn san hô có ba sọc nhạt trên nền xanh thẫm. Con cá lớn lên, và một ngày kia những sọc mới, mảnh, đứng ở giữa các sọc cũ. Có một thứ gì đó trong da giữ nguyên *khoảng cách*, chứ không giữ nguyên số sọc.

Cho đến giờ, chương nào cũng có một cái ao, một cái bình hay một con tàu mà mọi thứ trong đó được trộn đều. Không ai hỏi *ở đâu*. Chương này hỏi. **Một loài vật hay một gene lan trên bản đồ như thế nào? Và làm sao đốm và sọc có thể sinh ra từ một thứ chỉ biết trộn?**

Sữa trong tách trà không bao giờ tự gom lại thành giọt. Vì thế câu hỏi thứ hai nghe như một câu đùa dở. Năm 1952, Alan Turing xem nó là chuyện nghiêm túc, và ta sẽ đi theo lập luận ấy với hai cái ô và một cây bút chì.

## Mục tiêu

Sau chương này bạn có thể:

- trộn một dãy ô bằng tay, và viết tăng trưởng cùng di chuyển trong một phương trình;
- tính tốc độ của một mặt sóng từ hai con số đo được, và kiểm tra đơn vị;
- dùng hai ô để giải thích vì sao trộn có thể làm một sự khác biệt lớn thêm;
- cân nhắc bằng chứng cho thấy một loài vật có, hay không, tạo hoa văn theo cách này.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi.

::: check chk:f5-13-ready
1. Một phân tử nhỏ đi lang thang ngẫu nhiên và ra xa được 1 milimét trong một khoảng thời gian. Nó cần bao lâu để ra xa 3 milimét? (Tập C1, Vì sao tế bào nhỏ.)
2. Một khuẩn lạc có 100 vi khuẩn, cứ mỗi giờ lại nhân đôi. Sau ba giờ có bao nhiêu? (Tập F1, Tăng trưởng.)
3. $\mathrm{d}N/\mathrm{d}t = rN(1 - N/K)$ cho điều gì khi $N$ thấp hơn $K$ rất nhiều, và khi $N = K$? (Chương 4, Giới hạn của tăng trưởng.)
4. Đạo hàm của $\mathrm{e}^{-ax}$ theo $x$ là gì, và đạo hàm của kết quả ấy là gì? (Toán 3.0, Tập N1.)
5. Một hình tròn có diện tích 314 kilômét vuông. Bán kính của nó dài bao nhiêu? (Toán 3.0, Tập S7.)
:::

## Bản đồ của chương

@fig:f5-13-chapter-map cho thấy đường đi.

::: figure fig:f5-13-chapter-map {fig=f5-13-chapter-map width=1 alt="Một con đường với chín chặng trên ba hàng, mỗi chặng có một hình vẽ nhỏ. Dưới tiêu đề những thứ lan ra: 1, một đường thẳng; 2, trộn; 3, thêm tăng trưởng; 4, tốc độ; 5, kiểm tra. Dưới tiêu đề những hoa văn đứng yên: 6, hai chất; 7, động vật thật. Dưới tiêu đề nhìn lại: 8, qua các thang đo; 9, những ý nghĩ sai."}
Chín chặng. Năm chặng đầu đi theo một mặt sóng. Hai chặng tiếp theo tạo ra sọc và đốm.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Giả sử số chuột xạ hương tăng nhanh gấp bốn, còn chúng đi lang thang như cũ. Khi đó rìa vùng đất của chúng tiến nhanh gấp bốn, ít hơn thế, hay vẫn như cũ?
2. Hai căn phòng có chung một bức vách với những lỗ nhỏ. Trong mỗi phòng, một ngọn lửa sinh ra khói, và khói dập lửa. Hai phòng giống nhau, nhưng một ngọn lửa lớn hơn một chút xíu. Các lỗ có thể làm sự khác biệt này *lớn thêm* không?

Câu trả lời nằm ở @sec:how-fast-the-front-runs và @sec:spots-from-two-substances.
