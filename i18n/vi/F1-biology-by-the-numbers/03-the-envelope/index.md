---
title: Mặt sau phong bì
source: content/F1-biology-by-the-numbers/03-the-envelope/index.md
source_hash: 542e3a56
translator: agent:f1-ch03
reviewed_by: ""
---

::: figure fig:f1-03-opening-plate {fig=f1-03-opening-plate width=1 alt="Mặt sau một chiếc phong bì với một phỏng đoán được tính trên đó, viết thành một chuỗi thừa số. Nó đọc: ba triệu người trong thành phố, chia cho ba người một nhà, cho một triệu nhà; một nhà trong ba mươi có một cây đàn piano, cho ba mươi nghìn cây đàn; một người lên dây giữ một nghìn cây đàn trong một năm, cho khoảng ba mươi người lên dây. Dòng cuối được khoanh tròn: khoảng ba mươi người lên dây đàn piano. Không phép đo nào được thực hiện; chỉ các phỏng đoán được nhân lên."}
Câu hỏi của Enrico Fermi trên mặt sau một chiếc phong bì. Có bao nhiêu người lên dây đàn piano làm việc ở Chicago? Không ai tra cứu cả. Hãy tách câu hỏi thành các thừa số mà bạn có thể đoán từng cái, nhân chúng lại, và một bậc độ lớn vững vàng hiện ra: vài chục người lên dây, không phải vài trăm và không phải ba. Chương này dạy phương pháp đó và cách mang sự trung thực của nó đi suốt tới cuối.
:::

Có bao nhiêu người lên dây đàn piano làm việc ở thành phố Chicago? Enrico Fermi, một nhà vật lí từng dạy ở đó, thích ra cho sinh viên những câu hỏi như câu này, không có dữ liệu để tra cứu và không có lối vào hiển nhiên [@weinstein2008]. Điểm cốt không phải là những cây đàn. Nó là để cho thấy một người từ chối sợ hãi trước một con số khó vẫn có thể đạt tới một đáp số hữu ích, bằng cách bẻ câu hỏi thành những câu hỏi nhỏ hơn mà mỗi câu đều có một phỏng đoán hợp lí. Chicago có khoảng ba triệu người. Tính khoảng ba người một hộ, vậy khoảng một triệu hộ. Có lẽ một hộ trong ba mươi sở hữu một cây đàn piano, vậy khoảng ba mươi nghìn cây đàn. Một cây đàn được lên dây khoảng mỗi năm một lần, và một người lên dây, làm vài cây một ngày, theo kịp khoảng một nghìn cây đàn. Ba mươi nghìn cây đàn chia cho một nghìn mỗi người là khoảng ba mươi người lên dây. Danh bạ điện thoại thời đó ghi một con số gần với con số này, và không bước nào của phỏng đoán là gì hơn một cú chọc thô.

Đó là nước đi mà chương này được dựng trên. Bạn đã biết từ Chương 1 cách đặt một con số lên thang các cỡ, và từ Chương 2 cách nói trung thực bạn tin bao nhiêu chữ số của nó. Ở đây bạn học tạo ra một con số ngay từ đầu, cho một đại lượng không ai đưa cho bạn: số lá trên một cây, số hồng cầu trong một giọt máu, số kiến trên một cánh đồng. Công cụ là ước lượng trên mặt sau phong bì, và nó có ba phần, mỗi phần là một mục của chương này. Tách đại lượng thành các thừa số mà bạn có thể đoán. Cho mỗi thừa số một thấp và một cao trung thực, như bạn đã học làm cho một phép đo. Gộp một thấp và một cao thành một con số giữa theo đúng cách, qua [[order-of-magnitude]] của chúng, và mang bề rộng đi suốt tới cuối.

Phần cuối là nơi tay nghề nằm, và đó là lí do chương này đứng cạnh Chương 2. Một phỏng đoán "giữa 10 và 1000" là một [[honest-range]] như mọi khoảng khác, và con số đơn trung thực để thay cho nó không phải trung bình thường. Bạn sẽ thấy vì sao, và gặp trung bình nhân, cái giữa đúng cho những con số trải qua các luỹ thừa của mười. Tới cuối bạn có thể làm một ước lượng, phát biểu nó với một khoảng, và kiểm nó từ một hướng thứ hai, dấu hiệu chắc chắn nhất rằng một phỏng đoán là vững.

## Mục tiêu

Sau chương này bạn có thể:

- làm một ước lượng cho một đại lượng không ai đo, bằng cách tách nó thành các thừa số mà bạn có thể đoán từng cái và nhân chúng lại;
- cho mỗi thừa số một thấp và một cao trung thực, như bạn đã học làm cho một phép đo ở Chương 2;
- lấy trung bình nhân của một thấp và một cao, và nói vì sao nó là cái giữa đúng cho những phỏng đoán trải qua các luỹ thừa của mười;
- mang thấp và cao đi suốt qua phép nhân, để đáp số ra dưới dạng một khoảng chứ không phải một điểm trơ trọi;
- kiểm một ước lượng từ một hướng thứ hai, độc lập, và đọc sự khớp nhau trong vòng một hệ số như là sự ủng hộ;
- chấm ước lượng của chính bạn so với một số đếm thật dưới dạng một tỉ số, và nói tỉ số đó cho biết điều gì.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại chỗ được nêu tên sau câu hỏi. Các đáp án ở đầu phần lời giải.

::: check chk:f1-03-ready
1. Bậc độ lớn là gì, và có bao nhiêu bậc độ lớn ngăn cách 100 với 100000? (Tập F1, Chương 1.)
2. Hãy cho một số đếm đã đo dưới dạng một khoảng trung thực, một thấp và một cao, thay cho một điểm. Vì sao khoảng là báo cáo trung thực? (Tập F1, Chương 2.)
3. Nhân $2 \times 10^{2}$ với $3 \times 10^{3}$ và viết đáp số bằng kí hiệu khoa học. (Toán phổ thông.)
4. Tính $\sqrt{4 \times 9}$, và trung bình thường $(4 + 9)/2$. Cái nào trong hai lớn hơn? (Toán phổ thông.)
5. Viết "khoảng một trăm nghìn" bằng kí hiệu khoa học, và nói nó khẳng định bao nhiêu chữ số có nghĩa. (Tập F1, Chương 2.)
:::

## Bản đồ của chương

Lối đi qua chương ở trong @fig:f1-03-chapter-map. Nó theo một phương pháp qua một ví dụ chạy suốt, số lá trên một cây, và dựng phương pháp từng bước một. Trước hết là toàn bộ ý tưởng, với những người lên dây đàn piano. Rồi ba nước đi: tách thành các thừa số, đặt một thấp và một cao cho mỗi cái, và gộp chúng bằng trung bình nhân. Rồi lần chạy đầy đủ trên cái cây, một phép kiểm từ một hướng thứ hai, và cùng phương pháp ấy căng ra qua các thang của sự sống. Bài thực hành của @sec:the-leaves-on-a-tree chỉ cần một cái lọ và ít gạo, nên bạn có thể làm nó ngay ngày đầu.

::: figure fig:f1-03-chapter-map {fig=f1-03-chapter-map width=0.9 alt="Một lối đi với bảy chặng, xếp thành hai hàng, mỗi hàng đọc từ trái sang phải, mỗi chặng có một hình nhỏ. Những người lên dây đàn piano: một chiếc phong bì với một đáp số khoanh tròn. Tách thành các thừa số: một con số phân nhánh thành một tích các con số nhỏ hơn. Một thấp và một cao: một ngoặc trên một đường. Trung bình nhân: một điểm giữa một thấp và một cao trên một thang các chục. Số lá trên một cây: một cái cây với một nhánh con được chỉ ra. Kiểm từ một hướng thứ hai: hai mũi tên gặp nhau. Ước lượng qua các thang: một hàng những vật lớn dần."}
Bảy chặng. Chặng đầu cho thấy toàn bộ phương pháp trên những cây đàn piano của Fermi. Ba chặng giữa dựng nó: tách thành các thừa số, cho mỗi cái một thấp và một cao, và lấy trung bình nhân. Ba chặng cuối chạy nó đầy đủ trên số lá của một cây, kiểm đáp số theo một cách thứ hai, và mang phương pháp từ một lọ gạo tới sự sống của một hành tinh.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai là hữu ích: bạn sẽ biết đúng lúc bạn đổi ý.

1. Nghĩ tới một cái cây lớn trong một công viên vào mùa hè. Nó mang bao nhiêu lá, tới luỹ thừa của mười gần nhất? Hãy viết phỏng đoán tốt nhất duy nhất của bạn, và cái thấp nhất và cao nhất mà bạn sẽ không sốc.
2. Phỏng đoán thấp của bạn cho một thừa số nào đó là 10 và phỏng đoán cao của bạn là 1000. Bạn phải chọn một con số để thay cho cặp này. Trung bình thường của chúng, 505, có phải lựa chọn tốt nhất, hay con số đơn nên nhỏ hơn? Hãy nói vì sao.

@sec:the-leaves-on-a-tree trả lời câu hỏi thứ nhất, và @sec:the-geometric-mean trả lời câu hỏi thứ hai.
