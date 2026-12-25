---
title: Ghi chú
source: content/F4-experiments-and-statistics/06-look-first/notes.md
source_hash: db603028
translator: agent:f4-ch06
reviewed_by: ""
---

## Nói về nó

1. Thói quen nhìn trước nghe giản dị đến mức tưởng không cần dạy, vậy mà nó là bước hay bị bỏ qua nhất. Bạn nghĩ vì sao nhiều báo cáo vẫn cho thấy một cột các trung bình nhóm mà không cho thấy các điểm? Cột dễ cho ai, cho người viết hay người đọc?
2. Trung vị giữ vững khi một giá trị xa dịch, còn trung bình thì không. Sự vững ấy có luôn là cái bạn muốn không? Hãy nghĩ một trường hợp mà giá trị xa là phần đáng chú ý, như một bệnh nhân duy nhất đã hồi phục, và nói bạn có còn tựa vào trung vị ở đó không.
3. Một giá trị xa là một điểm nằm tách khỏi phần còn lại, và chương nói hãy kiểm tra nó trước khi tin một tóm tắt. Khi nào một giá trị xa là một lỗi cần bỏ, và khi nào nó là một phép đo thật mà tóm tắt nên giữ? Bạn sẽ phân biệt hai cái bằng cách nào?

Một thứ để thử với một người bạn: mỗi người viết xuống một tập mười con số có trung bình là hai mươi, giữ kín, rồi hai người chỉ đổi cho nhau các trung bình và thử đoán hình dạng của nhau. Bạn sẽ đoán sai, đó là bài học. Rồi cho thấy các biểu đồ dải và xem trung bình đã bỏ ra bao nhiêu.

## Lịch sử

Biểu đồ hộp và thói quen nhìn trước đều đến từ John Tukey, người đã đặt chúng ra trong *Exploratory Data Analysis* vào năm 1977 [@tukey1977]. Tukey lập luận rằng trước khi bạn khớp một mô hình hay chạy một phép thử, bạn nên vẽ dữ liệu theo những cách giản dị và để bức tranh gợi ý điều cần hỏi, và ông dựng một bộ công cụ nhỏ gồm các biểu đồ, biểu đồ hộp nằm trong đó, mà một người có thể vẽ bằng tay tại bàn. Biểu đồ hộp gói tóm tắt năm số vào một hình dạng mà mắt đọc được trong tích tắc, và nó được dựng sao cho nhiều nhóm có thể ngồi cạnh nhau trên một thang.

Cảnh báo rằng một tóm tắt có thể khớp nhau trong khi dữ liệu không khớp đã được nêu trong cùng thập niên bởi Francis Anscombe, người năm 1973 đã dựng bốn tập dữ liệu nhỏ cùng trung bình, cùng độ trải và cả cùng một đường khớp, và cho thấy chúng trông khác hẳn nhau một khi vẽ ra [@anscombe1973]. Bốn tập của ông vẫn còn được dùng để dạy điểm rằng con số không thay thế được một biểu đồ. Mãi về sau, Tracey Weissgerber cùng các đồng nghiệp của bà đã rà qua các tạp chí sinh học và cho thấy biểu đồ cột của dữ liệu nhóm vẫn ở khắp nơi, vẫn giấu các mẫu nhỏ và các hình dạng lẻ, và kêu gọi vẽ từng điểm hoặc một biểu đồ hộp thay vào chỗ nó [@weissgerber2015].

## Nơi ý tưởng được dùng

Nhìn trước đứng trước mọi phương pháp theo sau trong tập sách này. Chương 7 biến độ trải bạn đọc khỏi một biểu đồ thành một con số, độ lệch chuẩn, và Chương 8 hỏi một kết quả có thể nằm xa sự thật bao nhiêu. Phép thử hoán vị của Chương 9 và giá trị p của Chương 10 đều đọc một khác biệt mà lẽ ra bạn nên đã thấy trong một biểu đồ trước. Khi bạn đến phép so sánh hai nhóm của Chương 11, bước đầu là vẽ hai nhóm cạnh nhau, dưới dạng biểu đồ hộp hoặc từng điểm, và chỉ khi đó mới thử chúng. Giá trị xa bạn học nêu ra ở đây trở lại mỗi khi một phép đo đơn lẻ đe dọa lái cả một kết quả.

## Sách khác

- *Exploratory Data Analysis* là cuốn đã dựng biểu đồ hộp và thói quen vẽ dữ liệu trước; các biểu đồ của nó được làm ra để vẽ bằng tay [@tukey1977].
- *The Analysis of Biological Data* cho thấy mọi loại biểu đồ trên dữ liệu sinh học thật và giữ các bức tranh đi trước các công thức [@whitlock2020].

## Các bài báo chính

- Tukey đặt ra biểu đồ hộp và lí lẽ cho việc vẽ dữ liệu trước khi thử nó [@tukey1977].
- Anscombe dựng bốn tập dữ liệu cùng chia các tóm tắt mà khác nhau khi nhìn, để cho thấy một biểu đồ không phải tùy chọn [@anscombe1973].
- Weissgerber cùng các đồng nghiệp cho thấy biểu đồ cột nhóm vẫn thường gặp đến đâu trong sinh học, và nên vẽ gì thay vào đó [@weissgerber2015].
