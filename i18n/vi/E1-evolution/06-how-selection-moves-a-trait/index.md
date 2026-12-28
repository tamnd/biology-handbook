---
title: Chọn lọc làm dịch chuyển một tính trạng thế nào
source: content/E1-evolution/06-how-selection-moves-a-trait/index.md
source_hash: ad48fb7f
translator: agent:e1-ch06
reviewed_by: ""
---

::: figure fig:e1-06-opening-plate {fig=e1-06-opening-plate width=1 alt="Một hình vẽ gồm hai nửa. Nửa trái là ngô của Illinois. Một bắp ngô ghi 1896 đứng trên một hình vuông gồm một trăm ô nhỏ, trong đó năm ô được tô. Một bắp ngô ghi sau 100 thế hệ đứng trên một hình vuông có hai mươi ô được tô. Một mũi tên nối hai bắp. Nửa phải là ba em bé sơ sinh quấn khăn, một em nhỏ nặng 1,4 kilôgam, một em vừa nặng 3,6 kilôgam và một em lớn nặng 4,8 kilôgam, bên dưới là số trẻ mất trong mỗi trăm trẻ: 68, 2 và 7."}
Chọn lọc có thể làm dịch chuyển một tính trạng, và cũng có thể giữ nó đứng yên. Trái: lượng dầu trong hạt của một dòng ngô, mỗi ô được tô ứng với khoảng một gam trong mỗi trăm gam hạt [@li2019]. Phải: trẻ sinh ở một bệnh viện tại London từ 1935 đến 1946, cùng số trẻ mất trong mỗi trăm trẻ, đã làm tròn [@karn1951; @coop2020]. Các hình không vẽ theo tỉ lệ.
:::

Năm 1896, Cyril Hopkins, một nhà hoá học ở Đại học Illinois, đo lượng dầu trong 163 bắp của một giống ngô. Trung bình là 4,69 gam dầu trong mỗi trăm gam hạt. Ông gieo hạt của 24 bắp nhiều dầu nhất, giữ thửa ruộng đó tách riêng, rồi làm lại đúng như thế với vụ thu hoạch của nó. Những người khác tiếp quản thửa ruộng, và công việc vẫn còn tiếp tục khi đã trồng hơn một trăm vụ. Sau 100 thế hệ, trung bình là 20,37, gấp hơn bốn lần con số đầu tiên, và dòng ngô vẫn chưa chạm tới giới hạn trên [@li2019; @moose2004].

Bây giờ hãy nhìn một tính trạng khác, nơi chọn lọc cũng tác động nhưng lại làm một việc khác. Từ 1935 đến 1946, một bệnh viện ở London ghi lại cân nặng của từng em bé và em có sống hay không. Trong số các em nặng gần 1,4 kilôgam, khoảng hai phần ba đã mất. Trong số các em lớn nặng gần 4,8 kilôgam, khoảng một phần mười bốn đã mất. Trong số các em nặng gần 3,6 kilôgam, chưa đến một phần năm mươi đã mất [@karn1951; @coop2020]. Các ca tử vong lấy đi trẻ ở cả hai đầu, nên trung bình gần như không bị đẩy đi đâu. Vì vậy chương này hỏi một câu. Khi một số cá thể để lại nhiều con hơn những cá thể khác, một tính trạng dịch chuyển bao xa trong một thế hệ, và khi nào nó đứng yên tại chỗ?

## Mục tiêu

Sau chương này bạn có thể:

- tìm giá trị thích nghi trung bình của một quần thể, và đổi số cá thể sống sót thành giá trị thích nghi tương đối;
- theo dõi tỉ lệ của một allele qua một thế hệ chọn lọc bằng một bảng, rồi bằng một công thức;
- nói vì sao chọn lọc loại một allele lặn có hại nhanh lúc đầu và chậm về sau;
- tìm tỉ lệ mà tại đó chọn lọc giữ lại cả hai allele khi thể dị hợp sống tốt nhất;
- phân biệt chọn lọc vận động, ổn định và phân hoá từ một đồ thị của giá trị thích nghi;
- đo xem một nhà chọn giống chọn mạnh đến đâu, và đọc hệ số di truyền như độ dốc của một đường thẳng;
- tiên đoán thế hệ sau bằng phương trình nhà chọn giống, và nêu những trường hợp tiên đoán ấy sai;
- tách thay đổi của một trung bình thành hai phần của phương trình Price.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:e1-06-ready
1. Một con chuột có kiểu gene $Aa$. Trứng của nó có thể mang những allele nào, và với tỉ lệ bao nhiêu? (Tập G1, Chương 2.)
2. Mười con chuột có các kiểu gene $AA$, $AA$, $AA$, $Aa$, $Aa$, $Aa$, $Aa$, $aa$, $aa$, $aa$. Allele $A$ chiếm tỉ lệ bao nhiêu trong 20 bản sao của chúng? (Chương 1.)
3. Hãy nêu ba điều phải đúng thì chọn lọc tự nhiên mới làm thay đổi một quần thể. (Chương 2.)
4. Hai dòng vi khuẩn mọc cạnh nhau, và dòng thứ nhất có giá trị thích nghi tương đối 1,1. Tỉ số của dòng thứ nhất so với dòng thứ hai thay đổi thế nào sau mỗi thế hệ? (Chương 5.)
5. Tính trạng số lượng là gì, và biến dị môi trường là gì? (Tập G1, Chương 15.)
:::

## Bản đồ của chương

Lối đi qua chương nằm trong @fig:e1-06-chapter-map. Ba chặng đầu theo dõi một gene có hai allele, nơi bạn đếm được từng bản sao. Chặng thứ tư nhìn vào cả một dải giá trị. Ba chặng cuối theo dõi một tính trạng do nhiều gene chi phối, nơi không ai đếm nổi các allele và một số trung bình phải làm thay việc đó.

::: figure fig:e1-06-chapter-map {fig=e1-06-chapter-map width=1 alt="Một lối đi có bảy chặng, bốn chặng ở hàng trên đi từ trái sang phải và ba chặng ở hàng dưới đi từ phải sang trái, mỗi chặng là một hình nhỏ trong vòng tròn. 1, một thế hệ: các chấm có hai sắc độ, ít đi sau một mũi tên. 2, nhiều thế hệ: một đường cong đi xuống rồi thoải dần. 3, ưu thế thể dị hợp: hai đường cong gặp nhau ở một mức. 4, ba dạng chọn lọc: một dốc, một đồi và một thung lũng. 5, bố mẹ và con: một đám điểm có một đường thẳng. 6, phương trình nhà chọn giống: hai ngọn đồi, ngọn này lệch sang phải ngọn kia một chút. 7, phương trình Price: một thanh chia làm hai phần."}
Bảy chặng, từ các bản sao của một gene đến một phương trình đúng cho mọi tính trạng.
:::

Bạn không cần đại số nào ngoài phép nhân, phân số và dấu ngoặc. Mỗi công thức đến sau một bảng có số, và mỗi chữ cái được giải thích bằng lời ở nơi nó xuất hiện lần đầu. Khi một dòng chữ cái làm bạn vấp, hãy thay các số trong bảng vào rồi đọc tiếp.

## Tiên đoán

Hãy viết câu trả lời cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy.

1. Trong một quần thể lớn, một nửa số bản sao của một gene là một allele làm chết mọi con non nhận hai bản sao. Một bản sao thì không gây hại. Phải qua bao nhiêu thế hệ để allele ấy chỉ còn một bản sao trong một trăm: khoảng 5, khoảng 20, hay khoảng 100?
2. Một người làm vườn trồng đậu có quả dài trung bình 10 cm. Chị chỉ giữ hạt giống của những cây có quả dài trung bình 12,5 cm. Quả của vụ sau sẽ dài trung bình bao nhiêu: 10 cm, 12,5 cm, hay một giá trị ở giữa? Bạn cần biết gì để nói rõ hơn?

@sec:many-generations trả lời câu hỏi thứ nhất, và @sec:the-breeders-equation trả lời câu hỏi thứ hai.
