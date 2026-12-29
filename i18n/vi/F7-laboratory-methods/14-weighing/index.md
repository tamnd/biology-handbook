---
title: Cân phân tử
source: content/F7-laboratory-methods/14-weighing/index.md
source_hash: "b9335e82"
translator: agent:f7-ch14
reviewed_by: ""
---

::: figure fig:f7-14-opening-plate {fig=f7-14-opening-plate width=1 alt="Từ trái sang phải: một cây kim với những dấu cộng trong nước, một chóp nước ở đầu kim, rồi các giọt mang dấu cộng, càng đi càng nhỏ. Ba giọt chứa một chuỗi cuộn gọn. Rồi chuỗi ấy bay đi với các dấu cộng và không còn nước, qua một cái lỗ trên tường."}
Một protein rời nước và bay lên. Hình không theo đúng tỉ lệ: một giọt lúc đầu rộng gấp chừng một trăm lần chuỗi nằm trong nó, hoặc hơn.
:::

Một cây kim kim loại, lỗ mảnh hơn sợi tóc, chĩa vào một tấm chắn có một lỗ nhỏ. Nước pha một chút acid rỉ qua cây kim. Giữa kim và tấm chắn là một điện áp khoảng 2 000 vôn.

Ở đầu kim, nước không tụ thành giọt tròn. Nó bị kéo thành một cái chóp, và từ mũi chóp toả ra một màn sương mịn đến mức bạn chỉ thấy nó trên nền tường tối. Phía sau lỗ của tấm chắn, một cái bơm hút không khí đi. Màn sương khô dần trên đường, và thứ từng tan trong nó bay tiếp vào chân không.

Trong nước này có tan một protein, khối lượng gần 70 000 g/mol, mỗi phân tử khoảng 10 000 nguyên tử. Đun protein cho nó bay hơi thì nó cháy khét như trứng trong chảo khô. Trong màn sương, nó bay lên nguyên vẹn.

Một lát sau, máy tính ghi ra những con số, chẳng hạn 877,4216. Sau một giờ nó có một danh sách tên của hàng nghìn protein. Không bộ phận nào của máy từng thấy một chữ cái nào của protein. Máy chỉ đo xem những thứ đang bay chuyển động thế nào trong điện trường. **Làm sao một cái tên lại đi ra từ một phép cân, và làm sao bạn biết những tên nào sai?**

Câu trả lời cho nửa sau chỉ tốn một dòng của một chương trình máy tính. Nó đọc ngược một cuốn sách.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích hai cách làm cho một phân tử lớn bay lên, và nói máy đo điều gì;
- tự tay cắt một trình tự như trypsin cắt, và cộng ra khối lượng của một mảnh;
- tìm điện tích của một peptide từ khoảng cách giữa các đỉnh của nó, rồi tìm khối lượng;
- đọc các chữ cái của một peptide từ những bậc giữa các phần vỡ trong một phổ thật;
- nói phép tìm kiếm tìm ra một cái tên như thế nào, và nó không thể tìm ra những protein nào;
- ước lượng từ một danh sách đọc ngược xem bao nhiêu tên trong danh sách là sai, và nói con số ấy bỏ qua điều gì.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên. Các câu trả lời ở đầu phần lời giải.

::: check chk:f7-14-ready
1. Trong phổ khối của một phân tử nhỏ, ion phân tử cho biết điều gì? (Tập F3, Chương 16, Nó là ai?)
2. Hai nguyên tử là đồng vị của cùng một nguyên tố. Ở chúng cái gì giống nhau, cái gì khác nhau? (Tập F2, Chương 1, Các nguyên tố của sự sống.)
3. Khi một amino acid nằm trong chuỗi protein thì nó còn lại gì, và phân tử nào đã mất đi? (Tập M1, Chương 3, Đọc một trình tự.)
4. Vì sao các mảnh protein rời cột vào những lúc khác nhau? (Chương 6, Cột sắc ký.)
5. Một phép kiểm định xét 1 000 trường hợp không có gì cả, và báo động nhầm ở 5 phần trăm trong số đó. Bạn chờ bao nhiêu lần báo động nhầm? (Tập F4, Chương 10, Giá trị p.)
:::

## Bản đồ của chương

@fig:f7-14-chapter-map cho thấy lối đi. Protein phải bay lên, các mảnh của nó được cân hai lần, các khối lượng nhận được tên, và những cái tên phải qua một phép thử.

::: figure fig:f7-14-chapter-map {fig=f7-14-chapter-map width=1 alt="Bảy ô đánh số trong ba hàng. Làm cho bay lên: 1 màn sương, 2 một phép cắt. Cân: 3 điện tích, 4 cái thang. Đặt tên: 5 tìm kiếm, 6 đọc ngược, 7 cỡ khác. Mỗi ô có một hình vẽ nhỏ, và các mũi tên dẫn từ hàng này sang hàng kia."}
Lối đi qua chương. Các số là các mục.
:::

## Tiên đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Một peptide có khối lượng 1 752,83 bay một lần với một proton thêm vào và một lần với hai. Máy báo khối lượng chia cho điện tích. Bạn chờ hai con số nào?
2. Một peptide vỡ ra giữa đường bay, và máy cân các phần. Các phần ấy phải thoả điều gì thì bạn mới đọc được chữ cái từ chúng?
3. Một chương trình so một phổ với một cuốn sách gồm những trình tự thật, và với chính cuốn sách ấy đọc ngược. Phổ ấy chỉ toàn nhiễu. Chương trình tìm thấy cặp khớp tốt nhất ở cuốn nào thường hơn?

Các mục 3, 4 và 6 trả lời, theo đúng thứ tự này.
