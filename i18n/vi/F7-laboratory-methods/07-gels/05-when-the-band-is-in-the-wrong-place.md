---
title: Khi vạch đứng sai chỗ
source: content/F7-laboratory-methods/07-gels/05-when-the-band-is-in-the-wrong-place.md
source_hash: "592ed3cb"
translator: agent:f7-ch07
reviewed_by: ""
---

Nấm men làm bánh sống được nhờ đường ăn, vì nó đưa ra ngoài tế bào một enzyme cắt đôi loại đường này. Enzyme ấy tên là invertase. Gene của nó viết ra một chuỗi 60 600 g/mol [@uniprotsuc2yeast]. Trên gel SDS, enzyme lấy từ bên ngoài tế bào đứng giữa 100 000 và 140 000, thành một vệt nhoè rộng [@esmon1981]. Bản gel sai, gene sai, hay không cái nào sai?

Bản gel đo xem một chuỗi mặc áo chạy được bao xa. Khối lượng là một kết luận. Kết luận ấy đứng vững khi protein chưa biết mặc áo giống các protein của thang chuẩn. @fig:f7-07-wrong-place cho thấy năm trường hợp mà vạch và gene không khớp nhau.

::: figure fig:f7-07-wrong-place {fig=f7-07-wrong-place width=1 alt="Một bản gel nền nhạt có sáu làn. Các mức chuẩn ở bên trái là 150, 100, 75, 50, 25 và 15 nghìn. Ở các làn khác, một đường cam đứt nét chỉ chỗ ứng với khối lượng của chuỗi trần. Protein mang đường là một vệt nhoè rộng từ 100 đến 140, với đường đứt nét ở 61. Protein có nhiều acid có vạch ở 38 và đường đứt nét ở 26,5. Protein còn cuộn gấp đứng dưới đường đứt nét của nó. Protein mất một đầu đứng dưới đường đứt nét của nó. Vạch cuối cùng đứng đúng trên đường đứt nét và được vẽ bằng hai màu."}
Năm vạch gây nhầm. Đường đứt nét chỉ khối lượng mà trình tự cho. Hai trường hợp đầu dùng giá trị của hai protein nấm men, ba trường hợp còn lại là ví dụ với số đặt ra.
:::

## Năm nguyên nhân, năm phép thử

*Đường.* Khoảng một nửa khối lượng của invertase là đường, gắn vào chuỗi ở nhiều chỗ [@trimblemaley1977]. Đường làm phân tử to hơn mà không nhận SDS. Chúng cũng khác nhau giữa bản sao này và bản sao kia, nên vạch thành một vệt nhoè.

::: evidence ev:f7-07-sugar-smear (Có phải đường tạo ra vệt nhoè?)
*Câu hỏi.* Vì sao invertase từ bên ngoài tế bào nấm men đứng quá cao và thành vệt nhoè?

*Phương pháp.* Brent Esmon, Peter Novick và Randy Schekman lấy đường ra bằng một enzyme cắt chúng khỏi chuỗi, rồi chạy lại protein [@esmon1981].

*Đối chứng.* Cùng protein ấy không qua xử lí, một vệt nhoè từ 100 000 đến 140 000.

*Kết quả.* Một vạch duy nhất ở 61 000, gần khối lượng mà gene viết ra.

*Loại trừ.* Rằng vệt nhoè là một hỗn hợp nhiều protein khác nhau, hoặc là một chuỗi bị gãy.

*Còn bỏ ngỏ.* Loại đường nào nằm ở chỗ nào. Bản gel không nói được điều đó.
:::

*Nhiều acid.* SDS mang điện âm, và một chuỗi có nhiều mạch bên âm đẩy nó ra. Chuỗi như thế mặc áo mỏng hơn và chạy quá chậm. Đây là câu trả lời cho tiên đoán thứ ba.

::: example ex:f7-07-acid-shift (Một protein nấm men nhiều acid, đoán trước vị trí)
Chuỗi nhẹ của clathrin nấm men, Clc1, có 233 gốc và khối lượng 26 532 [@uniprotclc1yeast]. Trên gel nó đứng ở 38 000. Trong các gốc của nó có 64 gốc là aspartate hoặc glutamate.

*Tỉ lệ acid* là $64/233 = 0.275$.

*Một quy tắc rút từ đo đạc.* Guan và cộng sự thu thập những protein có tỉ lệ từ 0,11 đến 0,51. Theo đường thẳng của họ, với mỗi gốc bản gel cộng thêm $276.5 \times 0.275 - 31.33 = 44.7$ [@guan2015].

*Vị trí đoán được* là $26532 + 233 \times 44.7 = 36900$.

*Điều cần giữ lại.* Bản gel cho 38 000, còn quy tắc cho 36 900. Vậy một vạch cao hơn 40 phần trăm chính là điều trình tự này phải cho. Đó không phải là dấu hiệu của một protein nhầm.
:::

*Một protein chưa duỗi ra.* Có những nếp gấp chịu được xà phòng khi mẫu không được đun nóng. [[green-fluorescent-protein>|Protein huỳnh quang màu lục]] là một ví dụ. Không đun, nó giữ nguyên nếp gấp và còn phát sáng ngay trong gel, và nó đứng thấp hơn khoảng 10 000 so với chính protein ấy sau khi được mở ra [@geertsma2008]. Phép thử là đun nóng một nửa mẫu rồi chạy hai nửa cạnh nhau.

*Mất một đầu.* Tế bào vỡ thả ra những enzyme cắt protein. Một chuỗi 102 000 mất một đầu có thể đứng ở 78 000. Nhiều khi vạch đầy đủ vẫn còn đó, yếu hơn. Các phép thử là mẫu tươi giữ lạnh, một chất chặn những enzyme ấy, và một [[antibody>|kháng thể]] nhận ra đầu kia của chuỗi (Chương 13, Kháng thể).

*Hai protein trong một vạch.* Một dịch chiết nấm men chứa hàng nghìn loại protein, còn một bản gel có chỗ cho chừng một trăm vạch. Vậy phần lớn các vạch của một dịch chiết đầy đủ chứa vài protein. Sai lầm này rất lặng lẽ, vì vạch đứng đúng ngay chỗ nó phải đứng.

| Chuyện gì đã xảy ra | Vạch đứng | Một phép thử |
| --- | --- | --- |
| đường trên chuỗi | quá cao, thành vệt nhoè | lấy đường ra |
| nhiều mạch bên acid | quá cao, sắc nét | đếm các gốc acid trong trình tự, hoặc cân protein (Chương 14) |
| còn cuộn gấp | thường quá thấp | đun nóng một nửa mẫu |
| mất một đầu | quá thấp | một kháng thể cho mỗi đầu |
| hai protein cùng khối lượng | đúng chỗ | tách chúng bằng một thứ khác với khối lượng |

::: check chk:f7-07-too-high
Một protein 50 000 đứng ở 65 000 thành một vạch sắc nét. Sau khi dùng enzyme lấy đường ra, nó vẫn đứng ở 65 000. Nguyên nhân nào bị loại, và bạn xem xét nguyên nhân nào tiếp theo?
:::

::: pitfall pit:f7-07-only-the-right-place (Đúng chỗ thì nói được ít)
"Vạch đứng ở khối lượng mong đợi" là bằng chứng yếu cho cái tên của một protein. Nhiều protein khác cũng có khối lượng ấy. Bằng chứng mạnh là một làn từ những tế bào không có gene đó. Ở làn ấy vạch phải biến mất.
:::

## Rời đường thẳng để vào mặt phẳng

Phép thử cuối trong bảng đòi một tính chất thứ hai. Tính chất nào không phụ thuộc vào tính chất thứ nhất? Hai chuỗi cùng khối lượng thường khác nhau về số gốc acid và số gốc base, và do đó khác nhau về [[isoelectric-point>|điểm đẳng điện]].

Tập M1 để lại cho bạn một câu hỏi: một miếng gel có pH thay đổi dần có phân loại được protein không? Hãy hình dung một dải gel acid ở một đầu và kiềm ở đầu kia. Một protein ở đầu acid mang điện dương và bị kéo về phía cực âm, vào chỗ gel ít acid hơn. Dọc đường nó mất dần các điện tích dương. Tại điểm đẳng điện, điện tích tổng của nó bằng không, và nó dừng lại. Nếu tình cờ trôi quá, nó trở nên âm và bị kéo về. Vì thế mỗi protein tụ lại ở pH của riêng nó và ở yên đó.

::: definition def:f7-07-isoelectric-focusing (Điện di tụ điểm đẳng điện) {lean="none: a term of laboratory work"}
**Điện di tụ điểm đẳng điện** dùng điện trường kéo các protein qua một dải pH thay đổi dần, cho đến khi mỗi protein dừng lại ở pH mà điện tích tổng của nó bằng không.
:::

Ở đây không được dùng SDS, vì điện tích của nó sẽ che mất điện tích của protein. Năm 1975 Patrick O'Farrell đặt hai cách nối tiếp nhau. Trước hết là một thanh gel mảnh có pH thay đổi dần. Ông đặt thanh ấy dọc theo mép trên của một gel SDS và để các protein chạy từ đó ra, xếp theo khối lượng. Từ *E. coli* ông đếm được 1 100 vết, trong khi một bản gel thường cho thấy vài chục vạch [@ofarrell1975].

@fig:f7-07-second-dimension cho thấy ý tưởng ấy. Hai vết màu lam có cùng một khối lượng, và một gel SDS duy nhất sẽ cho thấy chúng thành một vạch.

::: figure fig:f7-07-second-dimension {fig=f7-07-second-dimension width=1 alt="Một dải gel có pH thay đổi dần từ 4 đến 7 nằm phía trên một bản gel vuông. Các mũi tên dẫn từ dải xuống bản gel. Bản gel có khoảng 130 vết to nhỏ khác nhau. Ở bên trái ghi các khối lượng 100, 50, 25 và 15 nghìn. Hai vết màu lam đứng ở cùng một độ cao, một vết gần pH 4,8 và một vết gần pH 6,3. Ba vết màu cam cùng độ cao đứng sát nhau thành một hàng gần pH 5,4, và vết bên phải to nhất."}
Protein được phân loại trước theo pH rồi theo khối lượng, một ví dụ với số đặt ra và các vết đặt theo rút thăm. Màu lam: hai protein cùng khối lượng. Màu cam: một protein không có, có một hoặc có hai nhóm phosphate, từ phải sang trái.
:::

Hãy nhìn hàng ba vết màu cam. Một nhóm phosphate thêm điện tích âm mà hầu như không thêm khối lượng. Vì thế một protein mang một phosphate đứng lệch một bước nhỏ về phía acid, ở cùng độ cao. Một hàng vết như những hạt ngọc trên sợi dây là một gợi ý về [[protein-phosphorylation>|sự phosphoryl hoá protein]]. Đối chứng là một bản gel thứ hai sau khi một enzyme đã lấy các phosphate ra. Khi đó cả hàng phải trở thành một vết.

::: check chk:f7-07-row-of-spots
Một protein cho bốn vết thành một hàng ở cùng độ cao. Sau khi dùng enzyme lấy phosphate ra, chỉ còn một vết. Đó là vết nào trong bốn vết, vết nghiêng về phía acid nhất hay ít acid nhất?
:::
