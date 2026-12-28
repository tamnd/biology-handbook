---
title: Ghi chú
source: content/F4-experiments-and-statistics/14-lines/notes.md
source_hash: a560269d
translator: agent:f4-ch14
reviewed_by: ""
---

## Bàn về nó

1. Chương nói vẽ biểu đồ phân tán trước khi tính tương quan. Vậy mà tương quan là một con số còn đồ thị mất nhiều thời gian hơn để đọc. Vì sao đồ thị vẫn đáng vẽ trước? Một tương quan bằng không có thể giấu điều gì mà đồ thị sẽ cho thấy ngay?
2. Một tương quan chặt có thể dự đoán tốt mà không giải thích gì, như tiếng gáy dự đoán nhiệt độ. Khi nào một dự đoán tự nó là đủ, và khi nào bạn cần biết cả nguyên nhân? Hãy nghĩ tới một bác sĩ đọc một dấu hiệu so với một nhà khoa học tìm một cách điều trị.
3. Tung độ gốc của đường thẳng con dế là một nhịp gáy dưới không. Con số đó vô nghĩa, vậy mà đường thẳng cần nó để nằm đúng chỗ. Làm sao một con số không có nghĩa thật vẫn làm việc có ích trong một tóm tắt?

Một điều để thử với một người bạn: mỗi người bí mật đặt ra năm cặp số, vài cặp nằm sát một đường thẳng và vài cặp rải rác, rồi các bạn chỉ trao đổi các biểu đồ phân tán, không có giá trị, và cố đoán tương quan của nhau đến một chữ số thập phân trước khi tính ra. Bạn sẽ cảm được mắt đã đọc được bao nhiêu phần của tương quan.

## Lịch sử

Tóm tắt hai phép đo bằng một đường thẳng lớn lên từ việc nghiên cứu di truyền. Francis Galton, khi đo chiều cao của cha mẹ và con cái đã trưởng thành của họ trong thập niên 1880, thấy rằng cha mẹ cao có con cao hơn mức trung bình nhưng, theo lệ thường, thấp hơn cha mẹ. Cha mẹ thấp có con thấp hơn mức trung bình nhưng, theo lệ thường, cao hơn cha mẹ. Ông gọi sức kéo về mức trung bình này là hồi quy, và đường thẳng ông vẽ qua đám điểm chiều cao giữ cái tên đó, nên đường đã khớp của chương này vẫn là đường hồi quy [@galton1889]. Trong một bài báo năm 1888 Galton cũng cho thấy rằng một con số duy nhất, mà ông viết là $r$, có thể đo hai phép đo đi cùng nhau chặt đến đâu, dạng đầu tiên của hệ số tương quan [@galton1888].

Karl Pearson cho hệ số này dạng hiện đại, dạng dùng trong chương này, là tích trung bình của các phép đo chuẩn hoá, và giữ chữ $r$ [@pearson1896]. Con dế được làm xuyên suốt chương có lịch sử nhỏ riêng: Amos Dolbear ghi nhận năm 1897 rằng nhịp gáy của một loài dế cây tăng đều theo nhiệt độ đến mức bạn có thể đọc nhiệt độ từ tiếng gáy, một mối quan hệ nay thường gọi là định luật Dolbear [@dolbear1897].

## Ý này được dùng ở đâu

Biểu đồ phân tán, tương quan và đường hồi quy là những công cụ đầu tiên một nhà sinh học tìm đến khi có hai phép đo trên mỗi cá thể. Một nhà sinh lí học vẽ nhịp tim theo khối lượng cơ thể qua các loài, một nhà sinh thái học vẽ số loài theo diện tích của một hòn đảo, một nhà di truyền học vẽ một tính trạng ở cha mẹ theo cùng tính trạng đó ở con. Tương quan xếp hạng mỗi mối liên hệ chặt đến đâu, và đường thẳng cho tốc độ thay đổi theo đơn vị của dữ liệu. Các lời cảnh báo đi cùng các công cụ: một tương quan rút từ một cuộc khảo sát là manh mối cho một thí nghiệm, không phải một nguyên nhân, và một đường thẳng đọc quá rìa dữ liệu của nó đã đánh lạc hướng hơn một dự báo về tăng trưởng hay lan truyền. Cùng cách tách một phép đo thành một phần mà đường thẳng giải thích và một phần còn lại lớn lên, trong thống kê về sau, thành việc khớp nhiều đường thẳng cùng lúc.

## Sách khác

- *Natural Inheritance* là nơi Galton trình bày hồi quy cho đông đảo người đọc, với chiều cao của cha mẹ và con cái đã mở đầu chủ đề này [@galton1889].
- *The Analysis of Biological Data* đi qua biểu đồ phân tán, tương quan và hồi quy trên dữ liệu sinh học thật, với đồ thị đặt trước công thức [@whitlock2020].

## Các bài báo chính

- Galton dựng thước đo tương quan đầu tiên từ các số đo của cơ thể người [@galton1888].
- Pearson cho hệ số tương quan dạng hiện đại là tích trung bình của các phép đo chuẩn hoá [@pearson1896].
- Dolbear ghi lại sự tăng đều của nhịp dế gáy theo nhiệt độ [@dolbear1897].
