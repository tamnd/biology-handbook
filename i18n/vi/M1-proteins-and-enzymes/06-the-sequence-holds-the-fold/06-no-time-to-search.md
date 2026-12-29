---
title: Không kịp tìm kiếm
source: content/M1-proteins-and-enzymes/06-the-sequence-holds-the-fold/06-no-time-to-search.md
source_hash: "03e50110"
translator: agent:m1-ch06
reviewed_by: ""
---

Năm 1969 Cyrus Levinthal nói với một hội nghị ở Illinois cách gấp một protein cho "thanh nhã". Ông bắt đầu bằng một phép đếm. Hãy lấy một chuỗi 150 amino acid. Mỗi mắt xích xoay được quanh các liên kết của nó, và mỗi chỗ xoay đứng được theo vài cách. Ông đi tới một con số cỡ $10^{300}$ hình dạng. Vậy mà, ông nói, protein gấp xong trong vài giây, và trong khoảng ấy một chuỗi không thể thử quá chừng $10^{8}$ hình dạng [@levinthal1969]. **Làm sao nó tìm ra cái duy nhất ấy?**

::: estimate est:m1-06-blind-search (Tìm mò mất bao lâu?)
*Câu hỏi.* Một chuỗi thử lần lượt mọi hình dạng của nó. Việc này mất bao lâu?

*Đã biết.* Ribonuclease có 124 mắt xích, vậy có 123 khớp. Hãy cho mỗi khớp chỉ 3 vị trí. Cho chuỗi thử $10^{13}$ hình dạng trong một giây. Đó là cỡ tốc độ các nguyên tử dao động qua lại, nên không gì nhanh hơn được.

*Số hình dạng.* $3^{123} = 5 \times 10^{58}$.

*Thời gian.* $5 \times 10^{58}/10^{13} = 5 \times 10^{45}$ giây. Một năm có $3.2 \times 10^{7}$ giây, vậy đó là khoảng $10^{38}$ năm.

*So sánh.* Vũ trụ có tuổi khoảng $1.4 \times 10^{10}$ năm.

*Trả lời.* Cuộc tìm kiếm sẽ mất hơn $10^{27}$ lần tuổi vũ trụ.
:::

Người ta gọi đây là nghịch lí Levinthal. Ông coi nó là dấu hiệu rằng *không có* cuộc tìm mò nào cả. Chuỗi phải được dẫn đi, và ngay trong bài nói ấy ông đã đoán là dẫn thế nào. Những mắt xích gần nhau dọc theo chuỗi nhanh chóng tìm được chỗ tiếp xúc, và các chỗ tiếp xúc này dẫn tới những chỗ tiếp theo.

## Một trăm núm xoay

Một ổ khoá có 100 núm xoay, mỗi núm có 3 nấc. Nó mở khi mọi núm đều đúng. Nếu trước lúc đó nó không cho bạn biết gì, bạn phải đi qua tới $3^{100}$ cách đặt, một số có 48 chữ số.

Bây giờ hãy lấy một ổ khoá đã mòn. Mỗi núm kêu tách một cái khi nó đứng đúng. Bạn xoay núm thứ nhất tới khi nó kêu, rồi núm thứ hai, cứ thế. Nhiều nhất sau 300 lần xoay ổ khoá mở. Số cách đặt vẫn như trước, nhưng giờ một *phần* của lời giải đã cảm thấy được.

Một chuỗi cảm thấy những phần như thế. Khi ba mạch bên kị nước gặp nhau, chuỗi có năng lượng tự do thấp hơn trước một chút, và nó sẽ ở như vậy lâu hơn một chút. Năm 1992 Robert Zwanzig và cộng sự tính ra rằng một độ lệch nhỏ là đủ. Nếu mỗi bước sai chỉ tốn vài lần năng lượng nhiệt $RT$, cuộc tìm kiếm co lại từ tuổi vũ trụ xuống một khoảng thời gian vừa với sự sống [@zwanzig1992].

## Xuống dốc, có gồ ghề

Điều này cho một bức tranh khác về cuộc tìm kiếm. @fig:m1-06-funnel cho thấy hai cảnh quan năng lượng.

::: figure fig:m1-06-funnel {fig=m1-06-funnel width=1 alt="Hai cảnh quan với năng lượng theo chiều đi lên. Trái, đồng bằng có một cái hố: một đường phẳng với một giếng hẹp duy nhất đi xuống rất sâu. Một viên bi trên đồng bằng có mũi tên chỉ sang hai phía, và một chuỗi đã gấp đứng cạnh cái giếng. Phải, sườn dốc gồ ghề: một cái phễu rộng có vách không bằng phẳng. Một chuỗi mở nằm trên miệng phễu, một chuỗi gấp dở ở giữa và một chuỗi gọn ở đáy. Một mũi tên chỉ xuống dọc theo vách."}
Hai cách hình dung cuộc tìm kiếm. Trái: chỉ hình dạng hoàn chỉnh tốt hơn các hình dạng khác, nên một chuỗi phải nhờ may mới tìm ra cái hố. Phải: mỗi chỗ tiếp xúc tốt đưa chuỗi xuống thêm một chút. Chiều ngang là sự đa dạng của các hình dạng, rộng ở trên và hẹp ở dưới. Đây là hình vẽ một ý tưởng, không phải năng lượng đã đo.
:::

Ở bên trái chỉ hình dạng hoàn chỉnh là tốt, và mọi hình dạng khác tồi như nhau. Một chuỗi trên đồng bằng này tìm mò. Ở bên phải mỗi chỗ tiếp xúc tốt đều có ích. Nhiều con đường dẫn xuống, và những chuỗi khác nhau của cùng một protein có thể đi những đường khác nhau. Các gờ nhỏ là những chỗ tiếp xúc sai phải mở ra lại.

Vậy protein gấp nhanh vì sự rung lắc ngẫu nhiên dẫn chúng xuống dốc năng lượng [@dill2012]. Với một trình tự cho trước, vẫn khó nói trước bước nào đến theo thứ tự nào.

Vậy việc gấp nhanh tới đâu? Một mẩu 35 mắt xích của protein villin ở gà, được con người cải tiến, gấp xong trong 0,7 phần triệu giây ở \qty{27}{°C} [@kubelka2006]. Con số ấy gần với thời gian ngắn nhất mà lí thuyết cho phép với một chuỗi dài chừng đó [@kubelka2004]. Các protein lớn hơn cần từ vài mili giây tới vài phút.

## Vì sao ribonuclease mất 20 giờ

Nếu các protein nhỏ gấp xong trong chưa tới một giây, vì sao ống của Anfinsen cần lâu như thế? Vì các cây cầu. Bạn có thể dùng acid chặn việc khép cầu lại vào bất cứ lúc nào, tách các chuỗi ra, và xem mỗi cây cầu nằm ở đâu. Những cây đầu tiên khép chỗ này chỗ kia, và nhiều cây sai. Bước chậm nhất là đổi cây cầu sai lấy cây cầu đúng [@araiiwaoka2021]. Một chỗ tiếp xúc yếu bị sai là một gờ nhỏ trên đường xuống. Một liên kết cộng hoá trị bị sai là một cái hầm vách dựng đứng.

Trong tế bào có một enzyme giúp đỡ, protein disulfide isomerase, và nhiều giờ trở thành vài phút [@mullane2020]. Nó nằm trong [[endoplasmic-reticulum>|lưới nội chất]], nơi tế bào khép các cây cầu của những protein sẽ được gửi ra ngoài. Nó mở và khép cầu của bất cứ protein nào, còn trình tự quyết định cây nào ở lại.

## Giúp đỡ giữa đám đông

Một tế bào đông gần bằng lòng trắng trứng, và ở đó protein được [[ribosome>]] làm ra từng mắt xích một. Vậy vì sao chúng không vón cục? Nhiều protein đúng là cần giúp. *Chaperone* là những protein bắt lấy các protein khác khi phần kị nước của chúng còn hở, và cho chúng thời gian hoặc một căn phòng kín để gấp [@hartl2011]. Giống như isomerase, chúng giữ cho một chuỗi khỏi đi sai đường, và không mang bản vẽ nào về hình dạng của nó. Đôi khi mọi chuyện vẫn hỏng. Người ta tìm thấy các cục protein gấp sai trong não ở bệnh Alzheimer và bệnh Parkinson, và chúng góp phần gì thì còn đang được nghiên cứu. Tập C7 và Tập M6 sẽ quay lại chuyện này.

## Máy tính có đọc được nếp gấp không?

Nếu trình tự nắm giữ nếp gấp, phải có ai đó đọc được nó. Chương trình AlphaFold, được mô tả năm 2021, đã học từ các cấu trúc đã biết và từ các họ trình tự có liên quan, và nó tính ra hình dạng của nhiều protein chính xác gần bằng một thí nghiệm [@jumper2021]. Điều đó trả lời câu hỏi về *kết quả*. Chuỗi đi tới đó thế nào, nếp gấp bền tới đâu, và các chuỗi không có một hình dạng duy nhất làm gì thì vẫn còn ngỏ một phần. Tập M10 nói cho bạn cách dùng một cấu trúc dự đoán như thế và khi nào nên nghi ngờ nó.

::: check chk:m1-06-two-positions
Hãy làm lại phép ước tính với 2 vị trí cho mỗi khớp và 100 khớp. Cuộc tìm mò mất bao nhiêu năm với $10^{13}$ hình dạng trong một giây? (Dùng $2^{10} \approx 10^{3}$.)
:::

::: check chk:m1-06-isomerase
Một bạn cùng lớp nói: "Protein disulfide isomerase chính là cái khuôn mà Anfinsen đi tìm." Bạn trả lời thế nào?
:::
