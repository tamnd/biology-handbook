---
title: Chặn một enzyme
source: content/M1-proteins-and-enzymes/14-blocking-an-enzyme/index.md
source_hash: "f1ab0ad0"
translator: agent:m1-ch14
reviewed_by: ""
---

::: figure fig:m1-14-opening-plate {fig=m1-14-opening-plate width=1 alt="Hai cách nhìn một protein. Khung a: hình vẽ dải ruy băng của hai nửa bằng nhau, màu mận và màu xám, với một phân tử nhỏ màu cam trong đường hầm ở giữa. Khung b: phần giữa của đường hầm, phóng to. Một oxygen của phân tử màu cam nằm giữa hai aspartate 25 ở bên dưới. Phía trên nó, một phân tử nước chạm vào đầu của hai nắp."}
Protease của HIV với thuốc indinavir trong đường hầm của nó. Hình vẽ từ toạ độ của mục 1HSG [@chen1994]. (a) Enzyme có hai nửa bằng nhau. (b) Quả cầu đỏ là oxygen, quả cầu xanh là nitrogen, và đường chấm là liên kết hydrogen. Phần lớn enzyme được bỏ đi ở đây.
:::

Từ tháng Một năm 1994, chín phòng khám ở Hoa Kỳ theo dõi 1 255 người nhiễm HIV ở giai đoạn muộn, virus gây ra AIDS. Trong những tháng đầu năm 1995, người chết với tỉ lệ 29 trên mỗi 100 người trong một năm. Đến mùa xuân năm 1997, tỉ lệ ấy là 9 [@palella1998].

Người ta đã biết các thuốc chống virus từ trước, và mỗi thuốc giúp được một thời gian. Điều mới là cho nhiều thuốc cùng lúc, và có một loại mới trong số đó. @fig:m1-14-opening-plate cho thấy một thuốc thuộc loại ấy đang làm việc. Dải ruy băng màu mận và xám là một enzyme mà virus cần. Nó cắt một chuỗi protein dài thành các mảnh dùng để lắp một virus mới. Chuỗi ấy phải đi qua đường hầm ở giữa. Vật màu cam trong đường hầm là một phân tử nhỏ do một nhà hoá học làm ra, và nó không đi tiếp.

Enzyme có gần 200 amino acid, và phân tử nằm trong nó nặng khoảng một phần 35 của cả khối. Nó không làm gãy gì cả. Nó ngồi yên một chỗ, và thế là đủ. **Làm sao một phân tử nhỏ có thể chặn một enzyme, và làm sao bạn tìm ra nó chặn theo cách nào?**

Bạn sẽ gặp bảy phân tử như thế cùng câu chuyện của chúng. Chúng chặn theo bốn cách khác nhau. Bạn sẽ học cách phân biệt những cách này bằng hai phép thử đơn giản: thêm cơ chất, và rửa.

Chương này nói về cách enzyme làm việc. Nó không phải là lời khuyên về bất cứ thuốc nào. Những câu hỏi về thuốc của chính bạn thuộc về bác sĩ hoặc dược sĩ.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích theo từng bước một phân tử giống cơ chất làm chậm enzyme ra sao, và vì sao thêm cơ chất lại gỡ được nó;
- tính tốc độ khi có chất chặn cạnh tranh, và chơi lại chính mô hình ấy bằng một túi đậu;
- đọc từ một đồ thị xem chất chặn có cạnh tranh với cơ chất hay ngồi ở nơi khác;
- nói một dấu hoá học trên enzyme làm thay đổi điều gì, và một thí nghiệm với hai nhãn phóng xạ đã cho thấy aspirin để lại dấu ở đâu;
- giải thích vì sao penicillin ở lại trên enzyme của nó và vi khuẩn loại bỏ penicillin bằng cách nào;
- giải thích vì sao các chất chặn tốt nhất thường giống chặng giữa của phản ứng chứ không giống cơ chất;
- đánh giá một tuyên bố về một chất chặn từ các thí nghiệm đối chứng của nó.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:m1-14-ready
1. Một enzyme làm việc ở một nửa tốc độ cực đại của nó. Khi đó nồng độ cơ chất lớn bằng bao nhiêu, so với hằng số Michaelis? (Chương 11, Đo tốc độ.)
2. Hằng số phân li của một phức chất giảm từ \qty{1}{μmol/L} xuống \qty{1}{nmol/L}. Bạn ghép được giữ lỏng hơn hay chặt hơn, và theo hệ số nào? (Chương 8, Giữ lấy nhau.)
3. Chất trung gian tứ diện trong việc cắt một ester hay một amide là gì? (Tập F3, Chương 11.)
4. Một chất xúc tác hạ một rào cản. Nó phải giữ tốt nhất phần nào của đường vượt rào? (Chương 10, Enzyme tăng tốc phản ứng như thế nào.)
5. Một quá trình bậc một có hằng số tốc độ \qty{0.0693}{1/min}. Thời gian bán huỷ của nó là bao nhiêu? (Tập F2, Chương 12.)
:::

## Bản đồ của chương

@fig:m1-14-chapter-map cho thấy bảy trạm dừng. Ở mục 1 đến 3, chất chặn chiếm chỗ của cơ chất, ở mục 4 nó ngồi ở nơi khác, còn ở mục 5 và 6 nó để lại một dấu. Mục 7 giải thích vì sao có những chất chặn giữ chặt đến thế.

::: figure fig:m1-14-chapter-map {fig=m1-14-chapter-map width=1 alt="Bảy hình tròn nối với nhau bằng mũi tên: một phân tử màu cam trong trung tâm hoạt động của một enzyme; một túi đậu; một nấm mốc; một phân tử màu cam ở bên sườn một enzyme; một quả cầu màu cam gắn vào một enzyme; một bức tường gạch; một đường cong với một quả cầu màu cam trên đỉnh."}
Lối đi xuyên qua chương. Trong mọi hình của chương, enzyme màu mận, cơ chất màu xanh và chất chặn màu cam.
:::

## Dự đoán

Hãy viết câu trả lời của bạn ra giấy trước khi đọc tiếp, và giữ tờ giấy ấy.

1. Một chất chặn ngồi trong trung tâm hoạt động rồi rơi ra, lặp đi lặp lại. Bạn tăng cơ chất lên một trăm lần. Enzyme có lấy lại được tốc độ của nó không?
2. Một chất chặn khác chỉ bám được khi cơ chất đã nằm sẵn trong enzyme. Bạn tăng cơ chất lên một trăm lần. Lúc này điều gì xảy ra?
3. Một người uống aspirin một lần. Vài giờ sau không còn aspirin trong máu. Các tiểu cầu còn chịu ảnh hưởng của nó bao lâu: vài giờ, vài ngày hay vài tháng?

@sec:inhibitors-and-a-bag-of-beans trả lời câu hỏi thứ nhất, @sec:inhibitors-that-do-not-compete câu thứ hai, và @sec:aspirin-leaves-its-mark câu thứ ba.
