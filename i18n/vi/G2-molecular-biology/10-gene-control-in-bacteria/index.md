---
title: Điều hoà gene ở vi khuẩn
source: content/G2-molecular-biology/10-gene-control-in-bacteria/index.md
source_hash: "f86daf5c"
translator: agent:g2-ch10
reviewed_by: ""
---

::: figure fig:g2-10-opening-plate {fig=g2-10-opening-plate width=1 alt="Bên trái, một tế bào dài hai đầu tròn, bên trong đầy một sợi xám rối là DNA của nó, với chín chấm nhỏ màu cam rải dọc sợi. Một khung mảnh đánh dấu một chấm. Bên phải, khung ấy phóng to: một protein ức chế gồm bốn phần ngồi trên một đoạn DNA, trước ba gene nằm thành hàng là Z, Y và A."}
Một tế bào *Escherichia coli* có khoảng chín bản hoạt động của một protein ức chế [@garcia2011]. Chúng canh giữ ba gene trong số chừng 4 000 gene. Đây là hình vẽ. Các chấm to hơn thật rất nhiều.
:::

Mùa đông năm 1940, Jacques Monod ở Paris có trong tay một đường cong mà ông không giải thích được. Ông đã cho vi khuẩn ăn hai loại đường cùng một lúc. Chúng không ăn cả hai ngay. Chúng lớn lên, đứng lại một lúc, rồi lại lớn tiếp [@blaiseau2021].

Một vi khuẩn có khoảng 4 000 gene, và nó không đọc tất cả. Ở đây nó dùng loại đường này trước, loại kia sau, trong bình nào cũng vậy và ngày nào cũng vậy. Trong lúc ngừng, hẳn có gì đó bên trong tế bào đã thay đổi.

Cuộc đi tìm cái gì đó ấy kéo dài hơn hai mươi năm. Nó dẫn tới một protein hiếm đến mức mỗi tế bào chỉ có khoảng chín bản. Nó cũng dẫn tới một virus có thể nằm im qua nhiều thế hệ vi khuẩn, rồi bùng ra trong một thế hệ. **Một tế bào không biết nghĩ làm sao đọc một số gene của nó và để các gene khác đóng lại?**

Bạn sẽ rút câu trả lời từ những phép lai giữa các thể đột biến, như các nhà di truyền học đã làm trước khi có ai nhìn thấy một protein ức chế. Chính bạn điền vào bảng logic của họ. Sau đó bạn đặt những con số lên nó.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một đường cong sinh trưởng có hai pha, và nói tế bào làm gì trong lúc ngừng;
- từ một bảng các thể đột biến và thể lưỡng bội từng phần, đoán bộ phận nào của công tắc bị hỏng, và bộ phận ấy có đi khắp tế bào được không;
- nói protein ức chế của operon lac, operator, chất cảm ứng và CAP làm gì, và nêu một thí nghiệm cho mỗi thứ;
- giải thích vì sao glucose giữ các gene dùng lactose gần như im lặng, và nguyên nhân nào trong hai nguyên nhân làm phần lớn công việc;
- tính mức của một RNA thông tin từ tốc độ tổng hợp và thời gian bán huỷ của nó, và phân biệt thời gian bán huỷ với thời gian sống trung bình;
- theo dõi công tắc của phage lambda từ trạng thái yên lặng tới lúc bùng phát.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu sau câu hỏi. Các câu trả lời nằm ở đầu phần lời giải.

::: check chk:g2-10-ready
1. Hai thể đột biến thiếu cùng một enzyme. Bạn đưa DNA của cả hai vào một tế bào, và enzyme lại có. Điều này cho bạn biết gì? (Tập G1, Chương 7.)
2. Nói một dạng của gene trội so với dạng khác nghĩa là gì? (Tập G1, Chương 2.)
3. RNA polymerase làm gì ở một promoter? (Chương 5, Phiên mã.)
4. Một phân tử nhỏ gắn vào một enzyme ở xa trung tâm hoạt động, và enzyme chậm lại. Ta gọi việc này là gì, và làm sao nó tác động được từ xa? (Tập M1, Chương 15.)
5. Một protein có hằng số phân li \qty{1}{nmol/L} với bạn ghép của nó. Nó đầy đến mức nào khi bạn ghép tự do là \qty{1}{nmol/L}, và khi là \qty{10}{nmol/L}? (Tập M1, Chương 8.)
:::

## Bản đồ của chương

@fig:g2-10-chapter-map chỉ đường đi. Các mục 1 đến 3 dựng *công tắc* cho lactose, từ một đường cong tới các bộ phận. Mục 4 cho một tín hiệu thứ hai *bỏ phiếu*, là glucose. Mục 5 gắn cho RNA thông tin một *con số*. Mục 6 đem chính những bộ phận ấy vào một *virus*.

::: figure fig:g2-10-chapter-map {fig=g2-10-chapter-map width=1 alt="Sáu ô có đánh số xếp thành hai hàng, nối bằng mũi tên. Hàng đầu, công tắc: 1 hai loại đường, với một đường cong có bậc; 2 các thể đột biến, với một protein ức chế trên một vạch; 3 hai bản sao, với hai vạch DNA trong một tế bào. Hàng hai, thêm nữa: 4 glucose, với một DNA bị uốn cong; 5 bao nhiêu, với một đường cong đi lên; 6 một virus, với một phage."}
Đường đi qua chương. Các con số là số của các mục.
:::

## Tiên đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Một thể đột biến lúc nào cũng làm ra enzyme dùng lactose. Bạn đưa vào nó một bản thứ hai, lành lặn, của mọi gene dùng lactose. Bây giờ thể đột biến có dừng lại khi không có lactose không?
2. Hai RNA thông tin đứng ở cùng một mức trong một tế bào. Một loại có thời gian bán huỷ hai phút, loại kia mười phút. Cả hai gene đóng cùng một lúc. Mức nào đã lên nhanh hơn khi các gene mở, và mức nào bây giờ xuống nhanh hơn?

@sec:two-copies-tell-what-can-travel trả lời câu hỏi thứ nhất, và @sec:how-much-message-and-for-how-long trả lời câu hỏi thứ hai.
