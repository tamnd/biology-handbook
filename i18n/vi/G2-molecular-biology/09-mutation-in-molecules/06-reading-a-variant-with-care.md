---
title: Đọc một biến thể cẩn thận
source: content/G2-molecular-biology/09-mutation-in-molecules/06-reading-a-variant-with-care.md
source_hash: "b58fb93f"
translator: agent:g2-ch09
reviewed_by: ""
---

Đây là một trang trong báo cáo về DNA của một người. Nó được dựng ra cho chương này, và người ấy không có thật. Gene, hai biến thể đầu và tên của chúng thì có thật.

```text
Gene   Reference      Variant         Protein               Copies   Class
HBB    NM_000518.5    c.9T>C          p.(His3=)             two      benign
HBB    NM_000518.5    c.126_129del    p.(Phe42LeufsTer19)   one      pathogenic
X      (made up)      c.1021G>A       p.(Val341Ile)         one      uncertain significance
```

Các cột lần lượt là gene, trình tự tham chiếu, biến thể, protein, số bản sao và lớp. Giờ bạn đọc được từng cái tên trên trang này. Pathogenic nghĩa là "gây bệnh", benign nghĩa là "lành tính", và uncertain significance nghĩa là "ý nghĩa chưa chắc chắn". Hãy đi qua từng dòng, với một câu hỏi cho mỗi cột. Đây là bài tập đọc, không phải lời khuyên y tế. Người cầm một báo cáo về chính mình nên đem nó đến bác sĩ hoặc chuyên viên tư vấn di truyền.

## Khác so với cái gì?

Dòng thứ nhất nói rằng một chữ T đã thành C ở codon 3, trong cả hai bản sao của gene. Nghe thật tệ. Nhưng CAT và CAC đều nghĩa là histidine. Và hãy xem chữ C ấy phổ biến đến đâu. Dự án 1000 Genomes đọc DNA của 2 504 người từ 26 quần thể [@auton2015]. Trong 71 trên 100 gene beta-globin của họ, chữ C đứng ở chỗ này. Chữ T của trình tự tham chiếu là chữ hiếm hơn.

Trình tự tham chiếu là một cái thước mà mọi người đồng ý cùng dùng. Nó lấy từ DNA của vài người. Nó không phải là gene khoẻ mạnh, cũng không phải là gene mà phần lớn mọi người có. "Khác với trình tự tham chiếu" chỉ có nghĩa đúng như thế. Vì vậy các báo cáo dùng từ *biến thể*, vốn không nói gì về tác hại, và tránh từ *đột biến* [@richards2015].

Những cái tên ở cột thứ ba đếm từ trình tự tham chiếu ghi ở cột thứ hai. Dấu ngoặc ở cột thứ tư nói rằng thay đổi ở protein được suy ra từ bảng mã, chứ không ai nhìn vào protein [@dendunnen2016].

## Phổ biến đến đâu, và ở đâu?

Dòng thứ hai là việc mất CTTT ở @sec:lost-and-added-letters. Nó được tìm thấy ở những người có beta-thalassaemia, và nó không để lại chuỗi nào hoạt động được. Vậy lớp của nó không có gì lạ. Nhưng báo cáo ghi "một bản sao". Phần lớn những người có một bản sao đã đổi và một bản sao hoạt động tốt thì khoẻ mạnh, và từ để gọi họ là người mang, như Tập G1 đã kể. Lớp "gây bệnh" thuộc về biến thể. Nó không phải là một lời nói về con người ấy.

Một biến thể xuất hiện thường đến đâu là một trong những manh mối tốt nhất về lớp của nó. Một biến thể nằm trên 20 trong 100 nhiễm sắc thể không thể là nguyên nhân của một bệnh nặng chỉ gặp ở một trong 100 000 trẻ. Trong bản hướng dẫn năm 2015, tần số trên 5 phần trăm là bằng chứng mạnh rằng một biến thể vô hại [@richards2015]. Nhưng phải tra tần số ấy trong đúng nhóm người.

::: evidence ev:g2-09-wrong-class (Những biến thể vô hại bị gọi là có hại)
*Câu hỏi.* Trong các danh sách cho bệnh cơ tim phì đại, một bệnh của cơ tim, có những biến thể không thuộc về đó không [@manrai2016]?

*Phương pháp.* Arjun Manrai và cộng sự lấy những biến thể đã được công bố là nguyên nhân của bệnh này và tra chúng trong dữ liệu công khai của nhiều nghìn người. Rồi họ xem lại hồ sơ của một phòng xét nghiệm gene.

*Đối chứng.* Bệnh này ít gặp ở mọi nhóm. Vậy một biến thể gây ra nó cũng phải ít gặp ở mọi nhóm.

*Kết quả.* Năm biến thể phổ biến quá mức. Ở người Mĩ da đen, 1,5 đến 14,9 phần trăm nhiễm sắc thể mang chúng, còn ở người Mĩ da trắng là 0,01 đến 1,5 phần trăm. Mười ba người đã nhận báo cáo có những biến thể như thế, và bảy người trong đó được báo rằng biến thể là, hoặc được cho là, nguyên nhân của bệnh. Tất cả đều có tổ tiên châu Phi, hoặc tổ tiên không được ghi.

*Loại trừ.* Những biến thể này không thể gây bệnh với một lực nào đáng kể. Chúng từng được coi là nguyên nhân vì các nghiên cứu đầu tiên so sánh quá ít người có tổ tiên châu Phi. Theo tính toán của các tác giả, 200 người khoẻ mạnh trong đó có 20 người Mĩ da đen đã đủ cho 50 phần trăm cơ hội thấy ra sai lầm.

*Còn bỏ ngỏ.* Không ai biết bao nhiêu mục trong các danh sách là sai đối với những nhóm người còn ít được nghiên cứu hơn nữa.
:::

Sai lầm ấy có cái giá của nó. Một người sống với lời cảnh báo về trái tim mình, và anh chị em cùng con cái của người ấy cũng vậy.

Hãy cẩn thận cả với quy tắc 5 phần trăm. Trong nhóm châu Phi của Dự án 1000 Genomes, 10 trong 100 gene beta-globin mang thay đổi hình liềm, và hai bản sao của nó gây ra một bệnh nặng. Ở đây một bản sao bảo vệ khỏi sốt rét, và Tập G1 đã kể điều gì theo sau. Vậy một dòng bằng chứng là không đủ. Bản hướng dẫn cân nhắc nhiều dòng: kiểu thay đổi, tần số của nó, nó đi cùng bệnh ra sao trong các gia đình, và các phép thử trong tế bào.

## Năm từ cho mức độ chắc chắn

Có năm lớp: *gây bệnh*, *có khả năng gây bệnh*, *ý nghĩa chưa chắc chắn*, *có khả năng lành tính* và *lành tính*. Trong bản hướng dẫn, "có khả năng" chỉ mức chắc chắn trên 90 phần trăm [@richards2015]. Vậy các lớp không phải là năm mức nặng nhẹ của bệnh. Chúng là các bậc cho biết ta chắc chắn đến đâu.

Dòng thứ ba của báo cáo có một valine đã thành isoleucine. Trên thang của Kyte và Doolittle đây là một bước 0,3. Bạn có thể nghĩ "nhẹ", và có thể bạn đúng. Nhưng @ev:g2-09-wrong-class và haemoglobin S dạy ta thận trọng theo cả hai hướng. Nếu không có bằng chứng nào về biến thể này, lớp trung thực là *chưa chắc chắn*. Nó có nghĩa "chúng tôi không biết". Nó không có nghĩa "hơi nguy hiểm".

Một biến thể chưa chắc chắn có thể chuyển sang lớp khác khi nhiều người hơn đã được đọc, hoặc khi một phép thử đã được làm. ClinVar, một danh sách công khai, thu thập những gì các phòng xét nghiệm nói về các biến thể. Nó chứa hơn ba triệu biến thể, từ hơn 2 800 tổ chức [@landrum2025]. Vậy ngày tháng của một báo cáo có ý nghĩa, và bằng chứng đằng sau lớp của nó cũng vậy.

Một lối ra khỏi sự chưa chắc chắn là thử mọi biến thể trước khi có ai hỏi. Năm 2018 Gregory Findlay và cộng sự làm như vậy cho một phần lớn của một gene mà một số biến thể của nó làm tăng nguy cơ ung thư vú [@findlay2018]. Họ tạo ra gần 4 000 thay đổi một base, mỗi thay đổi trong những tế bào nuôi cấy không sống được nếu thiếu gene này. Rồi họ đếm xem tế bào nào bị mất đi. Phần lớn biến thể rơi vào hai nhóm, nhóm hoạt động được và nhóm không. Hơn 400 thay đổi sai nghĩa không hoạt động được. Khoảng 300 thay đổi làm giảm lượng bản tin. Bạn đã gặp cả hai con đường này trong chương.

::: lab lab:g2-09-what-a-zero-says (Một số không nói gì?) {kind=data data=beta-globin-variants hazard=0 minutes=40 people=none}
*Câu hỏi.* Nếu một bảng ghi tần số 0 cho một biến thể trong một nhóm, biến thể ấy có vắng mặt ở đó không?

*Dự đoán của bạn.* Bảng dựa trên khoảng 1 000 nhiễm sắc thể trong mỗi nhóm. Một biến thể phải hiếm đến đâu để một mẫu như thế bỏ sót nó nhiều hơn là bắt gặp: 1 trên 100, 1 trên 1 000, hay 1 trên 10 000?

*Cách làm.*

1. Mở `variants.csv` trong thư mục dữ liệu. Các cột AFR, AMR, EAS, EUR và SAS là các nhóm của Dự án 1000 Genomes, từ châu Phi, châu Mĩ, Đông Á, châu Âu và Nam Á. Chúng có 661, 347, 504, 503 và 489 người. Hãy ghi số nhiễm sắc thể của mỗi nhóm.
2. Đổi tần số thành số đếm. Bao nhiêu nhiễm sắc thể mang rs334 trong nhóm AFR? Bao nhiêu mang điểm dừng c.52A>T trong EAS?
3. Tìm tần số nhỏ nhất khác 0 trong bảng, và đổi nó thành số đếm.
4. Giả sử một biến thể có tần số thật là 1 trên 1 000. Khả năng một nhiễm sắc thể không có nó là 0,999. Hãy tính khả năng không nhiễm sắc thể nào trong 1 008 nhiễm sắc thể của EAS có nó.
5. Tìm tần số mà ở đó khả năng này giảm xuống 5 phần trăm.
6. Sáu hàng hoàn toàn không có tần số. Một ô trống có giống một số 0 không?

*Điều gì có thể sai.* Những người trong một nhóm là một mẫu từ vài nơi. Một biến thể có thể phổ biến trong một thung lũng và vắng mặt trong mẫu. Và tên các nhóm là tên của các mẫu. Chúng không phải là những loại người có sẵn trong tự nhiên.

*Tiếp theo.* Hãy tra cũng những biến thể ấy trong một bộ sưu tập công khai lớn hơn như gnomAD, và xem số 0 nào biến thành một số nhỏ.
:::

Số đếm là 132 cho rs334 và 6 cho điểm dừng. Tần số nhỏ nhất là của một hoặc hai nhiễm sắc thể. Khả năng ở bước 4 là $0.999^{1008} = 0.36$. Vậy hơn một phần ba các mẫu như thế sẽ bỏ sót một biến thể nằm trên 1 trong 1 000 nhiễm sắc thể. Để chắc 95 phần trăm là gặp ít nhất một bản sao, tần số phải vào khoảng 3 trên 1 000. Một số 0 nói "hiếm hơn cỡ đó". Một ô trống nói ít hơn: không có con số nào được đưa ra.

::: check chk:g2-09-two-people
Hai người có báo cáo với cùng một dòng: c.126_129del, gây bệnh. Một người khoẻ mạnh, người kia có beta-thalassaemia. Hãy nêu hai điều có thể giải thích việc này.
:::

::: check chk:g2-09-uncertain
Một người bạn nói: "Phòng xét nghiệm tìm thấy một biến thể ý nghĩa chưa chắc chắn, vậy chắc phải có gì đó hơi trục trặc." Bạn trả lời thế nào?
:::
