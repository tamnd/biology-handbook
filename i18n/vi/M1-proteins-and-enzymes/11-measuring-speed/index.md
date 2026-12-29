---
title: Đo tốc độ
source: content/M1-proteins-and-enzymes/11-measuring-speed/index.md
source_hash: "934aafdc"
translator: agent:m1-ch11
reviewed_by: ""
---

::: figure fig:m1-11-opening-plate {fig=m1-11-opening-plate width=1 alt="Một bàn thí nghiệm. Bên trái là một bể nước có nhiệt kế, trong đó đặt một cái bình. Ở giữa là năm bình nhỏ, và một ống hút treo phía trên một bình. Bên phải, một dụng cụ bằng đồng trên giá đỡ một ống thuỷ tinh, một đầu là ngọn đèn và đầu kia là thị kính. Một hình tròn phóng to cho thấy mặt số của nó."}
Berlin, khoảng năm 1912. Một bình chứa đường mía và enzyme nấm men đứng trong bể nước ở \qty{25}{°C}. Các mẫu được cho vào những bình nhỏ đựng soda, thứ làm enzyme dừng lại. Dụng cụ bằng đồng đo xem mỗi mẫu làm ánh sáng quay bao nhiêu độ. Đây là hình vẽ theo lời của bài báo, không theo ảnh chụp và không đúng tỉ lệ.
:::

Một cái bình đứng trong bể nước, trong phòng xét nghiệm của một bệnh viện ở Berlin. Trong bình có đường mía, một ít acetate và dịch chiết nấm men. Nước của bể giữ ở 25 độ, sai lệch không quá một phần hai mươi độ.

Sau một phút, một ống hút lấy \qty{25}{ml} ra khỏi bình và cho chảy vào soda. Soda làm enzyme dừng ngay. Sau bảy phút là mẫu tiếp theo, rồi một mẫu ở phút 14, một mẫu ở phút 26, cứ thế. Nửa giờ sau, có người lần lượt đổ từng mẫu vào một ống thuỷ tinh, nhìn qua ống về phía ngọn đèn và xoay một mặt số. Mặt số cho biết dung dịch đã làm ánh sáng quay đi bao nhiêu. Đọc sáu lần, lấy trung bình, rồi tới mẫu sau.

Leonor Michaelis điều hành phòng xét nghiệm này. Maud Menten, một bác sĩ từ Canada, đã đến làm việc ở đó. Trong bài báo mà hai người in năm 1913 có những bảng phút và độ, hết trang này sang trang khác, và một ý duy nhất gắn chúng lại với nhau [@michaelis1913]. Mọi cuốn giáo trình hoá sinh đến nay vẫn dạy ý ấy.

Không ai trong căn phòng đó nhìn thấy được một enzyme. Cũng không ai cân được nó, hay nói được trong bình có bao nhiêu. Tất cả những gì họ có là một tốc độ. **Tốc độ của một enzyme phụ thuộc vào điều gì, và một tốc độ có thể nói gì với bạn về những phân tử mà bạn không nhìn thấy?**

Bạn sẽ đọc bảng số của họ, và tìm ra vì sao tốc độ ngừng tăng khi bạn thêm đường mãi. Từ một sự thật ấy bạn sẽ dựng nên một định luật có hai hằng số, và hiểu mỗi hằng số nói gì và không nói gì. Rồi chính bạn sẽ khớp các con số của năm 1913, theo một cách tốt, và theo một cách quen dùng suốt nhiều thập kỉ nhưng kém hơn.

## Mục tiêu

Sau chương này bạn có thể:

- đo tốc độ ban đầu từ một đường diễn biến theo thời gian, và nói vì sao những phút đầu là quan trọng;
- dùng bức tranh về phức chất để giải thích vì sao tốc độ đi ngang;
- suy ra định luật tốc độ từ một trạng thái ổn định, và tính toán với nó;
- nói hằng số Michaelis và tốc độ cực đại nghĩa là gì, và khi nào hằng số thứ nhất *không phải* là hằng số liên kết;
- so sánh hai enzyme bằng hằng số xúc tác và bằng hiệu suất xúc tác;
- khớp một bảng tốc độ, và giải thích vì sao đồ thị đường thẳng có thể làm bạn hiểu lầm;
- nêu bốn trường hợp mà định luật không còn đúng.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu chưa trả lời được, hãy đọc lại nơi được nêu sau câu hỏi.

::: check chk:m1-11-ready
1. Tốc độ ban đầu là gì, và vì sao đó là tốc độ dễ đo cho sạch nhất? (Tập F2, Chương 12.)
2. Trong một phản ứng bậc một, bạn tăng chất phản ứng lên gấp đôi. Điều gì xảy ra với tốc độ? Còn trong một phản ứng bậc không? (Tập F2, Chương 12.)
3. Một protein có một loại túi, với hằng số phân li $K_\mathrm{d}$. Khi chất gắn tự do có nồng độ $K_\mathrm{d}$, bao nhiêu phần số túi đã đầy? (Chương 8, Giữ lấy nhau.)
4. Một enzyme làm một phản ứng nhanh lên. Nó làm gì với hằng số cân bằng? (Chương 10, Enzyme tăng tốc phản ứng như thế nào.)
5. Dung dịch chứa một dạng gương duy nhất làm gì với ánh sáng phân cực? (Tập F3, Chương 5.)
:::

## Bản đồ của chương

@fig:m1-11-chapter-map chỉ đường đi. Mục 1 và 2 nói về những gì bạn thấy trong một cái bình. Các mục 3 đến 5 dựng định luật và các hằng số của nó. Ở Mục 6 và 7 bạn dùng định luật cho dữ liệu và tìm giới hạn của nó, còn Mục 8 đưa nó ra khỏi cái bình.

::: figure fig:m1-11-chapter-map {fig=m1-11-chapter-map width=1 alt="Bản đồ gồm tám ô có số, chia ba nhóm. Trong bình: 1 tốc độ ban đầu, 2 đường đi ngang. Định luật: 3 trạng thái ổn định, 4 nửa tốc độ và tốc độ cực đại, 5 một enzyme. Đem ra dùng: 6 khớp một bảng, 7 nơi nó dừng, 8 qua các thang đo. Các mũi tên dẫn từ nhóm này sang nhóm kia."}
Đường đi qua chương. Các con số là các mục. Các mũi tên cho thấy bạn cần gì trước khi đi tiếp.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Một enzyme trong bình cắt đường với một tốc độ nào đó. Bạn tăng enzyme lên gấp đôi. Rồi trong một bình khác, bạn tăng đường lên gấp đôi. Tốc độ có tăng gấp đôi trong cả hai bình không?
2. Hai enzyme làm cùng một phản ứng. Enzyme A đạt một nửa tốc độ cực đại ở nồng độ cơ chất thấp, còn enzyme B ở nồng độ cao. Với một tế bào, enzyme nào tốt hơn?
3. Bạn có tám tốc độ đã đo. Bạn có thể khớp một đường cong với chúng, hoặc trước hết đổi chúng thành những số nằm trên một đường thẳng. Hai cách có khác nhau không?

@sec:speed-levels-off trả lời câu thứ nhất, @sec:half-speed-and-top-speed trả lời câu thứ hai, và @sec:speed-curve-or-straight-line trả lời câu thứ ba.
