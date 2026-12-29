---
title: Tốc độ thay đổi
source: content/F5-mathematical-models-in-biology/03-rates-of-change/index.md
source_hash: "7e29da41"
translator: agent:f5-ch03
reviewed_by: ""
---

::: figure fig:f5-03-opening-plate {fig=f5-03-opening-plate width=1 alt="Ba hình vẽ nhỏ xếp thành một hàng, dưới mỗi hình là một đồ thị. Bên trái là một ly cà phê, với đường cong hạ dần về không. Ở giữa là một tổ chim với sáu quả trứng lốm đốm, với đường cong hạ dần về một đường đứt nét. Bên phải là một con cò trắng đứng trong nước nông giữa những bụi lúa non, với đường cong đi lên dần tới một đường đứt nét."}
Ba thứ thay đổi theo cùng một kiểu quy luật: caffeine trong máu, hơi ấm của một ổ trứng khi chim mẹ đi vắng, và số cò trên một thửa ruộng. Các đường cong là hình vẽ của quy luật, không phải số đo.
:::

Bảy giờ tối, ở một nông trại, có ba chuyện nhỏ cùng xảy ra. Một chị uống cạn ly cà phê, vì tối nay còn phải làm sổ sách. Sau nhà, một con chim cút rời tổ đi kiếm ăn, và ổ trứng bắt đầu nguội. Còn ngoài thửa ruộng vừa cho nước vào lúc trưa, những con cò trắng đi lại giữa các bụi lúa. Suốt buổi chiều, có con bay tới, có con bay đi.

Với mỗi chuyện, hãy hỏi: nó thay đổi nhanh chừng nào, và tốc độ ấy phụ thuộc vào cái gì? Các câu trả lời nghe rất giống nhau. Mỗi giờ, cơ thể loại đi một phần số caffeine đang có. Mỗi phút, quả trứng mất đi một phần hơi ấm mà nó có hơn không khí. Mỗi giờ, một phần số cò bay đi nơi khác, và những con mới bay tới.

Chương 2 theo dõi sự thay đổi theo từng bước: mỗi năm một bước, mỗi lứa một bước. Cà phê thì không có bước. Nó rời khỏi máu ngay trong giây đầu, rồi giây kế tiếp, và cả lúc ba giờ sáng. Với những thứ như vậy, ta cần một quy luật cho mọi thời điểm. Quy luật ấy là một phương trình ngắn, và chương này chỉ hỏi một câu về nó. Nói bằng lời thì một phương trình của sự thay đổi nói gì?

## Mục tiêu

Sau chương này bạn có thể:

- biến một quy tắc theo bước thành một phương trình cho tốc độ;
- đọc một phương trình tốc độ như đọc một câu, và viết nó ra từ một câu chuyện;
- tính xem còn lại bao nhiêu khi những phần bằng nhau mất đi, và tìm thời gian bán huỷ từ số liệu;
- thử trên giấy logarit xem một sự giảm đi theo phần bằng nhau hay theo lượng bằng nhau;
- tìm mức cân bằng và thời gian để tới gần nó;
- kiểm tra đơn vị của một phương trình thay đổi, và nói được phép kiểm tra này không tìm ra cái gì.

## Bạn đã sẵn sàng chưa?

Nếu chưa trả lời được, hãy đọc lại chỗ được nêu sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:f5-03-ready
1. Trong mô hình một cái ao, biến trạng thái là gì và tham số là gì? Cho mỗi thứ một ví dụ. (Chương 1, Mô hình dùng để làm gì.)
2. Một quần thể 200 con bọ tăng thêm một phần mười sau mỗi bước. Sau hai bước có bao nhiêu con? (Chương 2, Những bước rời rạc.)
3. Một loài cây nhân đôi số cây trong năm ngày. Sau mười lăm ngày, số cây gấp bao nhiêu lần lúc đầu? (Tập F1, Chương 12.)
4. Thời gian bán huỷ của một chất phản ứng trong phản ứng bậc một là gì, và nó có phụ thuộc vào lượng ban đầu không? (Tập F2, Chương 12.)
5. Đạo hàm của $e^{3t}$ theo $t$ là gì, và hàm số nào có đạo hàm $1/x$ khi $x$ dương? (Giải tích phổ thông, hoặc Math 3.0, Tập N1.)
:::

## Bản đồ của chương

@fig:f5-03-chapter-map vẽ con đường đi, từ một loài cây nổi trên nước tới một phép kiểm tra tìm ra nhiều lỗi chỉ trong một phút.

::: figure fig:f5-03-chapter-map {fig=f5-03-chapter-map width=1 alt="Một con đường với bảy biểu tượng tròn. Một, cầu thang cùng một đường cong trơn: từ bước tới tốc độ. Hai, một ô với mũi tên đi vào và mũi tên đi ra: đọc phương trình. Ba, một đường cong đi xuống: những phần bằng nhau. Bốn, một đường thẳng đi xuống trên giấy kẻ: thử trên giấy log. Năm, một đường cong đi lên tới một đường đứt nét: tạo ra và mất đi. Sáu, một cái ly: trà nguội theo độ lệch. Bảy, một cái cân: kiểm tra đơn vị."}
Bảy chặng dừng. Hai chặng đầu dạy bạn đọc một phương trình của sự thay đổi, bốn chặng tiếp theo dạy dùng nó, và chặng cuối dạy kiểm tra nó.
:::

## Hãy dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ lại tờ giấy.

1. Thứ hai, mỗi giờ có 60 con cò bay tới ruộng, và mỗi con ở lại trung bình hai giờ. Số cò tăng lên rồi giữ nguyên. Thứ ba, mỗi giờ có 120 con bay tới và chúng ở lại lâu như hôm trước. Số cò đi tới mức ổn định trong một nửa thời gian, trong cùng thời gian, hay trong thời gian gấp đôi?
2. Hai ly trà đặt trong một căn phòng 25 °C, một ly ở 65 °C, ly kia ở 45 °C. Trong phút tiếp theo, ly nóng hơn mất số độ bằng ly kia, gấp khoảng hai lần, hay gấp khoảng bốn lần?

@sec:making-and-losing-at-once trả lời câu thứ nhất, và @sec:tea-cools-by-its-gap trả lời câu thứ hai.
