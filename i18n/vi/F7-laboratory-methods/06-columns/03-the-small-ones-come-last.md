---
title: Những phân tử nhỏ ra sau cùng
source: content/F7-laboratory-methods/06-columns/03-the-small-ones-come-last.md
source_hash: "8b8417a5"
translator: agent:f7-ch06
reviewed_by: ""
---

Những hạt trân châu nằm trong một cốc nước màu, và màu ngấm dần vào đến giữa hạt. Bây giờ hãy thả vài hạt đậu Hà Lan vào cốc. Đậu ở lại bên ngoài. Cùng một cái cốc có ít chỗ cho đậu hơn là cho chất màu.

Một cột phân loại theo kích thước được nhồi bằng những hạt như thế. Chúng làm từ một tấm lưới các chuỗi đường dài hoặc bằng nhựa, mềm và ngậm đầy nước, với những lỗ rộng vài phần triệu milimét. Các hạt đem đến chỗ ở, và chỉ thế thôi.

## Có chỗ cho kẻ nhỏ, không có chỗ cho kẻ lớn

Hãy theo dõi ba protein trong @fig:f7-06-pores-and-line. Protein lớn chỉ vừa cái lỗ rộng nhất, protein vừa lọt được hai trong ba lỗ, và protein nhỏ lọt được cả ba. Trong lỗ, chất lỏng đứng yên. Một phân tử ở đó nghỉ trong lúc dòng chảy đi qua bên ngoài, rồi nó lại lang thang ra.

Vậy protein nhỏ có nhiều chỗ để nghỉ, và protein lớn có ít. Protein lớn nhất ra *trước*, và protein nhỏ nhất ra *sau cùng*.

Nhiều người mắc bẫy ở đây. Cái rây trong bếp giữ lại những cục to, và trong một bản gel có điện áp, các mảnh nhỏ cũng chạy trước (Chương 7, Điện di trên gel). Ở đó các lỗ *chắn ngang* đường. Trong cột này, các lỗ nằm *bên cạnh* đường. Cái lỗ nào phân tử vào được thì cái lỗ ấy làm nó mất thời gian.

::: figure fig:f7-06-pores-and-line {fig=f7-06-pores-and-line width=1 alt="Khung a, lớp vỏ của một hạt có ba lỗ. Quả cầu lam lớn chỉ vào được lỗ rộng nhất, quả cầu lục vừa vào được hai lỗ, và quả cầu nâu đỏ nhỏ vào được cả ba. Một thước tỉ lệ chỉ 5 nanômét. Khung b, thể tích rửa giải theo khối lượng trên thang bội số mười. Năm điểm nằm gần một đường thẳng đi xuống. Một đường đứt nét dẫn từ 11,5 mililít tới đường thẳng rồi xuống một khối lượng giữa 20000 và 30000."}
(a) Các lỗ có ba độ rộng, với ba protein vẽ thành quả cầu theo cùng một tỉ lệ. Độ rộng của các lỗ do chúng tôi chọn. (b) Thể tích rửa giải và khối lượng của năm protein đã biết trên một loại cột, đọc từ sắc ký đồ của nhà sản xuất. Ba điểm có màu là ba quả cầu. Đường đứt nét đọc một protein chưa biết.
:::

::: definition def:f7-06-size-exclusion (Sắc ký loại trừ kích thước) {lean="none: a term of laboratory work"}
**Sắc ký loại trừ kích thước** tách các phân tử theo khoảng trống mà chúng tìm được trong các lỗ của hạt. Phân tử lớn bị chặn ngoài phần lớn các lỗ và rời đi trước. Phân tử nhỏ vào được nhiều lỗ hơn và rời đi sau. Phương pháp này còn gọi là lọc gel.
:::

Jerker Porath và Per Flodin công bố phương pháp năm 1959, với những hạt làm từ dextran, một chuỗi đường do vi khuẩn tạo ra [@porath1959]. Nó nhẹ nhàng, vì chất lỏng giữ nguyên từ đầu đến cuối và không có gì phải bị giật ra.

## Từ thể tích đến khối lượng

Peter Andrews biến phương pháp thành một kiểu cân. Năm 1964 Andrews cho các protein đã biết khối lượng chạy qua một cột hạt như thế, rồi vẽ thể tích rửa giải theo logarithm của khối lượng [@andrews1964]. Các điểm nằm gần một đường thẳng. Một năm sau, phạm vi đã trải từ 3 500 đến 820 000, và phần lớn protein tròn chứa ít đường rơi trên một đường cong trơn [@andrews1965].

Vì sao lại là logarithm? Hãy nhìn các con số của một nhà sản xuất cho một loại cột, với những hạt dành cho protein nhỏ [@cytivagelcal].

| Protein đã biết | Khối lượng (g/mol) | Thể tích rửa giải (mL) |
| --- | --- | --- |
| aprotinin | 6 500 | 15,36 |
| ribonuclease A | 13 700 | 12,90 |
| carbonic anhydrase | 29 000 | 10,86 |
| ovalbumin | 43 000 | 9,43 |
| ovotransferrin | 75 000 | 8,45 |

Khối lượng gấp đôi, từ 6 500 lên 13 700, đưa đỉnh ra sớm hơn khoảng 2,5 mL. Gấp đôi lần nữa, lên 29 000, đưa nó sớm hơn khoảng 2,0 mL. Những *thừa số* bằng nhau của khối lượng cho những *bước* gần bằng nhau của thể tích, và logarithm biến thừa số thành bước. Đường thẳng qua năm điểm là

$$V = 40.44 - 6.623 \log_{10} M$$

với $V$ tính bằng mL và $M$ bằng g/mol. Quy tắc này đến từ kinh nghiệm. Nó chấm dứt ở cả hai đầu: mọi phân tử quá lớn so với mọi lỗ đều ra ở cùng một thể tích, và mọi phân tử lọt được vào từng lỗ cũng vậy.

::: example ex:f7-06-read-back (Đọc một khối lượng từ đường thẳng)
Một protein chưa biết rời cột này ở 11,5 mL.

*Đảo ngược đường thẳng.* Ta cần $\log_{10} M = (40.44 - 11.5)/6.623 = 4.370$. Khối lượng là $10^{4.370} = 23400$ g/mol.

*Chắc chắn đến đâu?* Năm điểm đã biết lệch khỏi đường thẳng khoảng 0,3 mL. Chỉ có năm điểm đỡ đường thẳng, và điểm mới có độ lệch của riêng nó. Tính cả hai, khoảng tin cậy 95 phần trăm đi từ chừng 17 000 đến 33 000 g/mol. Chương 1, Từ mẫu đến con số, kể cách lập một khoảng như thế.

*Điều cần nhớ.* Cột nói "giữa 17 000 và 33 000". Nó không nói "23 400".
:::

Ngay cả một khoảng rộng như vậy cũng trả lời được vài câu hỏi. Protein ở dạng một mảnh hay bốn mảnh ghép lại? Nó có vón lại không? Muốn có khối lượng chính xác thì có những công cụ khác (Chương 14, Cân phân tử).

::: check chk:f7-06-read-back-two
Hãy dùng đường thẳng. Bạn chờ protein huỳnh quang màu lục, với $\log_{10} M = 4.430$, ra ở thể tích nào? Hãy so với phần mở đầu của chương.
:::

## Kích thước không phải là khối lượng

Đường thẳng giấu một giả định. Năm protein đã biết đều khá tròn và cuộn chặt. Nhưng cái lỗ không biết cân. Điều quan trọng là một phân tử đang lộn vòng cần bao nhiêu chỗ.

Một protein dài và mảnh quét một quả cầu rộng quanh nó khi lộn vòng. Nó tìm được ít lỗ, rời đi sớm, và trông nặng hơn thực tế. Một protein duỗi dài dễ dàng ra ở vị trí thuộc về một khối lượng gấp đôi [@erickson2009]. Fibrinogen của máu có khối lượng 387 000 và có dạng dài. Thyroglobulin có 606 000 và có dạng gọn. Thế mà fibrinogen cư xử như quả cầu lớn hơn, với bán kính 10,7 nm so với 8,5 nm. Andrews cũng đã thấy fibrinogen và một số protein chứa nhiều đường nằm lệch khỏi đường cong [@andrews1965].

Vậy câu nói chính xác là: "Protein ra ở nơi mà một protein tròn nặng 23 000 sẽ ra." Một đỉnh ra sớm quá có thể có nghĩa là một cặp, một khối vón, hay một hình dài.

::: evidence ev:f7-06-ring-of-six (Một chuỗi hay một vòng?)
*Câu hỏi.* Hsp104 của men bánh mì, tức protein X của tập này, làm việc dưới dạng một chuỗi hay nhiều chuỗi cùng nhau?

*Phương pháp.* Dawn Parsell, Anthony Kowal và Susan Lindquist tinh sạch protein rồi cho nó chạy qua một cột kích thước, khi có và khi không có một nucleotide như ATP trong chất lỏng. Họ cũng buộc các chuỗi kề nhau lại và nhìn các hạt bằng chùm electron [@parsell1994].

*Đối chứng.* Cùng protein ấy khi không có nucleotide.

*Kết quả.* Khi có nucleotide, protein rời cột như một hạt lớn hơn nhiều. Các chuỗi bị buộc phù hợp với con số sáu, và các bức ảnh cho thấy một cái vòng.

*Loại trừ.* Ý cho rằng riêng hình dạng dài đã giải thích được đỉnh ra sớm.

*Còn bỏ ngỏ.* Trong tế bào sống có bao nhiêu vòng và bao nhiêu chuỗi đơn cùng tồn tại.
:::

Một chuỗi Hsp104 có khối lượng 102 000 g/mol, vậy sáu chuỗi có 612 000. Một bản gel có xà phòng phá vỡ cái vòng và cho thấy 102 000. Cột kích thước cho thấy cái vòng. Cả hai đều đúng, vì chúng trả lời hai câu hỏi khác nhau.

Người đọc nên đòi xem gì? Trước hết là các protein đã biết, chạy trên cùng cột ấy trong cùng dung dịch đệm ấy. Rồi một phân tử quá lớn so với mọi lỗ, như dextran màu lam ở đầu chương, để đánh dấu thể tích của dòng chảy giữa các hạt. Và cuối cùng, mẫu được đưa vào trong bao nhiêu chất lỏng. Cột kích thước không giữ lại gì, nên một mẫu 2 mL không thể ra thành một đỉnh 1 mL.

::: check chk:f7-06-early-peak
Theo trình tự, một protein có khối lượng 30 000. Trên cột kích thước nó ra ở nơi mà một protein tròn nặng 60 000 sẽ ra. Hãy nêu hai cách giải thích, và một thí nghiệm phân biệt chúng.
:::
