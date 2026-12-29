---
title: Hàng nghìn bước, vài ngã tư
source: content/M2-metabolism/01-the-map-of-metabolism/02-thousands-of-steps-a-few-crossroads.md
source_hash: "33218978"
translator: agent:m2-ch01
reviewed_by: ""
---

Một người lạ phải học bản đồ của một thành phố. Học từng con phố theo thứ tự chữ cái sẽ mất nhiều năm. Có một cách hay hơn: trước hết hãy tìm những quảng trường nơi nhiều con phố gặp nhau. Bạn có thể làm như thế với bản đồ chuyển hoá, và việc này cần một bảng cùng một chút kiên nhẫn.

Cái bảng nằm cạnh chương này dưới dạng bộ dữ liệu `human-reactions`. Nó có một hàng cho mỗi phản ứng trong số 2 378 phản ứng mà Reactome xếp vào chuyển hoá của người [@reactome2026]. Mỗi hàng cho một cái tên, những gì đi vào và những gì đi ra. Hãy lấy một phân tử bất kỳ và đếm xem nó đứng ở bao nhiêu hàng. Một phân tử đứng ở nhiều hàng là một ngã tư. Người nghiên cứu mạng gọi nó là một hub.

::: lab lab:m2-01-roads-to-a-hub (Phân tử nào đứng ở các ngã tư?) {kind=data data=human-reactions minutes=45}
*Câu hỏi.* Pyruvate, acetyl-CoA, ATP và NADH tham gia bao nhiêu phản ứng của người, so với mười một phân tử khác?

*Dự đoán của bạn.* Hãy xếp mười lăm chất sau theo thứ tự, chất hay gặp nhất đứng trước: ATP, NADH, pyruvate, acetyl-CoA, glucose, glucose 6-phosphate, citrate, lactate, urea, cholesterol, glutamate, 2-oxoglutarate, alanine, aspartate, phenylalanine. Viết thứ tự ấy ra.

*Các bước.*

1. *Với một cây bút chì.* Cứ 238 hàng của bảng thì lấy một hàng. Như vậy được chín hàng, in ở đây dưới dạng rút gọn. Hãy đếm xem trong chín hàng có bao nhiêu hàng chứa ATP, pyruvate và nước.
2. *Với một máy tính.* Mở tệp `human-reactions.csv` trong một bảng tính. Với mỗi phân tử, đếm những hàng có tên ngắn của nó trong cột `in_` hoặc `out`. Mỗi hàng chỉ đếm một lần, kể cả khi cái tên đứng ở cả hai phía.
3. Dùng các tên ngắn của bảng: `PYR` cho pyruvate, `Ac-CoA`, `Glc` cho glucose, `G6P`, `CIT` cho citrate, `LACT`, `CHOL`, `L-Glu` cho glutamate, `2OG` cho 2-oxoglutarate, `L-Ala`, `L-Asp`, `L-Phe`. Chỉ đếm tên trọn vẹn: `PYR` cũng là phần cuối của `3MPYR`.
4. Xếp mười lăm số đếm của bạn theo thứ tự và so với dự đoán.

| Hàng | Những gì đi vào | Những gì đi ra |
| --- | --- | --- |
| 238 | cysteine, nước | pyruvate, hydrogen sulfide, ammonium, H⁺ |
| 476 | một inositol phosphate trong bào tương | chính nó trong lưới nội chất |
| 714 | gene của một thụ thể | thụ thể ấy trong màng ngoài |
| 952 | một sản phẩm của một acid béo, nước | chất ấy với hai nhóm OH |
| 1190 | một acyl-CoA có nhánh, nước | một hydroxyacyl-CoA |
| 1428 | hydroxyproline trong bào tương | hydroxyproline trong ti thể |
| 1666 | phosphoenolpyruvate, ADP, H⁺ | pyruvate, ATP |
| 1904 | pantetheine | pantothenate, cysteamine |
| 2142 | một thuốc chữa đái tháo đường, một kênh | hai thứ gắn với nhau |

*Từ số đếm đến câu trả lời.* Trong chín hàng bạn tìm thấy ATP một lần, pyruvate hai lần và nước ba lần. Một trên chín là 0,11, và với chín hàng thì phần này có độ bất định khoảng 0,10. Bảng đầy đủ có ATP ở 253 trên 2 378 hàng, tức là 0,106. Vậy cây bút chì cho đúng cỡ với ATP nhờ may mắn và nhờ lấy mẫu, còn với pyruvate thì nó cho con số quá cao: 35 hàng trên 2 378 là 0,015.

*Điều gì có thể sai.* Cái bảng đếm những gì có người đã viết xuống. Một phản ứng chạy cả hai chiều thường đứng ở đó hai lần. Hàng 476 dời một phân tử và không thay đổi gì ở nó. Hàng 714 hoàn toàn không phải một bước hoá học. Hàng 1904 quên mất nước. Và số hàng không nói gì về số gam đi qua.
:::

## Số đếm nói gì

@fig:m2-01-hub-counts cho thấy mười lăm số đếm.

::: figure fig:m2-01-hub-counts {fig=m2-01-hub-counts width=1 alt="Mười lăm thanh ngang, thanh này dưới thanh kia, kèm số phản ứng. ATP 253 và NADH 100 có màu nhạt với viền màu. Glutamate 57, acetyl-CoA 46, 2-oxoglutarate 42 và pyruvate 35 tô đầy màu. Alanine 17, glucose 16, aspartate 14, cholesterol 14, glucose 6-phosphate 13, phenylalanine 6, citrate 4, lactate 3 và urea 3 màu xám."}
Mỗi phân tử đứng trong bao nhiêu trên 2 378 phản ứng của người [@reactome2026]. Thanh nhạt: chất mang. Thanh đầy màu: bốn phân tử có khung carbon đứng ở các ngã tư. Thanh xám: chín chất khác.
:::

Bạn có đặt glucose gần đầu danh sách không? Nhiều người trong chúng ta sẽ làm thế. Nó là phân tử nổi tiếng nhất trong mười lăm chất, và nó đứng trong 16 phản ứng, chưa bằng một nửa của pyruvate. Nổi tiếng là một chuyện, ngã tư là một chuyện khác.

Bây giờ hãy nhìn cả 2 467 cái tên trong bảng. Gần một nửa trong số đó, 1 165 tên, đứng trong đúng một phản ứng. Giá trị giữa là 2. Điều đó trả lời câu hỏi thứ nhất trong phần dự đoán của bạn: một phân tử thường gặp có khoảng hai mũi tên, một vào và một ra, như một ngôi nhà trong phố nhỏ. Ở đầu kia, có mười cái tên mà mỗi tên đứng trong hơn một trăm phản ứng. Đó là nước, H⁺, NADPH, NADP, ATP, oxygen, phosphate, ADP, coenzyme A và NAD.

Mười cái tên ấy thuộc về xe cộ chứ không thuộc về đường phố. Nước và H⁺ góp mặt nhiều đến thế vì mọi thứ xảy ra trong nước. Những chất còn lại là chất mang, và Mục 4 nói về chúng. Hãy bỏ chúng ra, rồi hỏi những phân tử có khung carbon nào còn ở trên đầu. Glutamate đứng đầu với 57, ngang với một cái tên chung cho mọi acid béo dài. Rồi đến [[acetyl-coa]] với 46, 2-oxoglutarate với 42 và pyruvate với 35.

Bốn chất này là các ngã tư. Bạn đã gặp tất cả nếu bạn đã đọc tập F3 và M1:

- *pyruvate*, ba carbon, phần còn lại khi một phân tử đường bị cắt đôi;
- *acetyl-CoA*, hai carbon trên một chất mang, thứ mà cả đường lẫn chất béo đều trở thành;
- *2-oxoglutarate*, năm carbon (nhiều sách in α-ketoglutarate cho cùng phân tử này);
- *glutamate*, cũng năm carbon ấy với một nhóm amino, điểm gặp của nitrogen.

::: estimate est:m2-01-how-much-of-the-map (Vài cái tên chạm tới bao nhiêu phần của bản đồ?)
Hãy đếm những phản ứng có ít nhất một tên của một nhóm. Mọi con số đến từ cùng một bảng.

*Bốn ngã tư.* 149 trên 2 378 phản ứng, tức là $149/2378 \approx 0.06$. Bốn cái tên trên 2 467 là 0,16 phần trăm số tên, và chúng chạm tới 6 phần trăm số phản ứng. Như vậy là gấp gần bốn mươi lần phần của chúng.

*Ba chất mang,* mỗi chất ở mọi dạng: ATP hoặc ADP trong 257 phản ứng, NAD hoặc NADP có hay không có electron trong 368, coenzyme A trống hay đầy trong 258. Nhiều phản ứng dùng hai trong số đó, nên tổng chung nhỏ hơn phép cộng: 791 phản ứng, hay $791/2378 \approx 0.33$.

*Điều này nghĩa là gì.* Nếu bạn biết ba chất mang làm gì, bạn hiểu được đôi điều về một trên ba mũi tên. Bạn chưa biết hai mũi tên kia.
:::

::: check chk:m2-01-usual-molecule
Số phản ứng trung bình cho mỗi cái tên trong bảng là 3,9, còn trung vị là 2. Vì sao trung bình lớn hơn nhiều như thế? Con số nào cho bạn biết nhiều hơn về một phân tử thường gặp?
:::

## Có phải chỉ ở người mới thế?

Một bảng từ một cơ sở dữ liệu có thể đánh lừa ta. Có lẽ những người điền bảng thích pyruvate. Vậy hãy tìm một phép đếm thứ hai, do người khác làm, cho một sinh vật khác.

::: evidence ev:m2-01-hubs-in-a-bacterium (Một vi khuẩn có cùng những ngã tư ấy không?)
*Câu hỏi.* Các ngã tư là thói quen của một cơ sở dữ liệu, hay chúng cũng hiện ra ở một sinh vật rất xa chúng ta?

*Phương pháp.* Andreas Wagner và David Fell ghép lại phần chuyển hoá trung tâm của vi khuẩn đường ruột *Escherichia coli* từ các bài báo, khoảng 317 phản ứng với chừng 280 chất. Với mỗi chất họ đếm số láng giềng của nó, tức là mọi chất cùng có mặt với nó trong một phản ứng [@wagner2001].

*Đối chứng.* Họ đếm khi có và khi không có ATP, ADP, NAD và NADP. Các chất này đứng trong nhiều phản ứng đến mức chúng nối mọi thứ với mọi thứ.

*Kết quả.* Khi không có chúng, đứng đầu danh sách là glutamate với 51 láng giềng, pyruvate với 29, coenzyme A với 29, 2-oxoglutarate với 27, glutamine với 22, aspartate với 20 và acetyl-CoA với 17. Trung bình một chất có chưa tới năm láng giềng.

*Loại trừ.* Ý cho rằng các ngã tư chỉ là sở thích của những người xây Reactome, hay là điều riêng của động vật. Cả bốn ngã tư của chúng ta đều nằm trong bảy chất đầu của một vi khuẩn.

*Còn bỏ ngỏ.* Cả hai phép đếm được làm từ những gì đã biết, và các con đường trung tâm được nghiên cứu kỹ nhất. Một phần của kiểu mẫu này có thể đến từ chỗ người ta đã nhìn vào.
:::

Vì sao lại là những phân tử này? Một phần của câu trả lời là hoá học. Pyruvate, 2-oxoglutarate và acetyl-CoA đều nhỏ, và mỗi chất có một nhóm carbonyl, C=O, nơi dễ tạo và dễ cắt liên kết (tập F3 có các lý do). Một phân tử nhỏ có một cái tay cầm như thế có thể trở thành nhiều thứ. Phần kia là lịch sử. Cùng những ngã tư ấy có mặt ở vi khuẩn, thực vật và động vật, nên có lẽ chúng đã ở đó trước khi các nhóm này tách ra. Chương 16, Khi một bước bị hỏng, sẽ trở lại chuyện này.

::: check chk:m2-01-false-shortcut
Có người tính rằng hai phân tử bất kỳ trên bản đồ chỉ cách nhau hai bước: "glucose phản ứng với ATP, và ATP phản ứng với mọi thứ." Vì sao lối tắt này không phải là một con đường mà một nguyên tử carbon đi được?
:::

Giờ bạn đã có bốn ngã tư. Câu hỏi tiếp theo là các con đường làm gì ở đó. Chúng chạy vào hay chạy ra?
